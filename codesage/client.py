"""Thin wrapper around the Anthropic SDK with streaming output.

Keeping all API details in one place means the CLI never touches the SDK
directly — swapping models or providers is a one-file change.
"""
from __future__ import annotations

import os
import sys

DEFAULT_MODEL = "claude-opus-5"


class ConfigError(RuntimeError):
    """Raised when required configuration (the API key) is missing."""


class CodeSageClient:
    """Streams completions from Claude for a given system prompt + user message."""

    def __init__(self, model: str | None = None, api_key: str | None = None) -> None:
        key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not key:
            raise ConfigError(
                "ANTHROPIC_API_KEY is not set. Export it or add it to a .env file."
            )
        # Imported lazily so `--help` works without the dependency installed.
        from anthropic import Anthropic

        self._client = Anthropic(api_key=key)
        self.model = model or os.environ.get("CODESAGE_MODEL", DEFAULT_MODEL)

    def stream(self, system: str, prompt: str, *, out=sys.stdout) -> str:
        """Stream a single-turn response, printing tokens as they arrive.

        Returns the full response text so callers can reuse it.
        """
        chunks: list[str] = []
        with self._client.messages.stream(
            model=self.model,
            max_tokens=4096,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        ) as stream:
            for text in stream.text_stream:
                out.write(text)
                out.flush()
                chunks.append(text)
        out.write("\n")
        return "".join(chunks)
