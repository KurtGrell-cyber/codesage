"""Command-line interface for codesage."""
from __future__ import annotations

import argparse
import pathlib
import sys

from . import __version__, prompts
from .client import CodeSageClient, ConfigError


def _load_dotenv() -> None:
    """Minimal .env loader (no dependency) — only sets vars that aren't already set."""
    env = pathlib.Path(".env")
    if not env.is_file():
        return
    for line in env.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        import os

        os.environ.setdefault(key.strip(), value.strip())


def _read_file(path: str) -> str:
    p = pathlib.Path(path)
    if not p.is_file():
        print(f"error: no such file: {p}", file=sys.stderr)
        raise SystemExit(1)
    return p.read_text(encoding="utf-8", errors="replace")


def _client(args: argparse.Namespace) -> CodeSageClient:
    try:
        return CodeSageClient(model=args.model)
    except ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2)


def _cmd_file(args: argparse.Namespace, system: str, template: str) -> int:
    code = _read_file(args.file)
    prompt = template.format(file=args.file, code=code)
    _client(args).stream(system, prompt)
    return 0


def cmd_explain(args): return _cmd_file(args, prompts.EXPLAIN, "Explain this file `{file}`:\n\n```\n{code}\n```")
def cmd_fix(args):     return _cmd_file(args, prompts.FIX, "Review and fix `{file}`:\n\n```\n{code}\n```")
def cmd_review(args):  return _cmd_file(args, prompts.REVIEW, "Review this code from `{file}`:\n\n```\n{code}\n```")


def cmd_generate(args: argparse.Namespace) -> int:
    _client(args).stream(prompts.GENERATE, args.description)
    return 0


def cmd_chat(args: argparse.Namespace) -> int:
    client = _client(args)
    print("codesage chat — type 'exit' or Ctrl-D to quit.\n")
    while True:
        try:
            prompt = input("you › ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if prompt.lower() in {"exit", "quit"}:
            break
        if not prompt:
            continue
        print("sage › ", end="")
        client.stream(prompts.CHAT, prompt)
        print()
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="codesage", description="AI code assistant powered by Claude.")
    parser.add_argument("--version", action="version", version=f"codesage {__version__}")
    parser.add_argument("--model", help="Override the model (default: claude-opus-5)")
    sub = parser.add_subparsers(dest="command", required=True)

    for name, help_text, fn in (
        ("explain", "Explain what a file does", cmd_explain),
        ("fix", "Find and fix bugs in a file", cmd_fix),
        ("review", "Review a file for quality", cmd_review),
    ):
        p = sub.add_parser(name, help=help_text)
        p.add_argument("file", help="Path to a source file")
        p.set_defaults(func=fn)

    g = sub.add_parser("generate", help="Generate code from a description")
    g.add_argument("description", help="What to build, in plain language")
    g.set_defaults(func=cmd_generate)

    c = sub.add_parser("chat", help="Interactive chat with the assistant")
    c.set_defaults(func=cmd_chat)

    return parser


def main(argv: list[str] | None = None) -> int:
    _load_dotenv()
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
