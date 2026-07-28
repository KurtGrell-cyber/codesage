<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:D97757,100:6366F1&height=170&section=header&text=codesage&fontSize=56&fontColor=ffffff&animation=fadeIn&desc=An%20AI%20code%20assistant%20for%20your%20terminal,%20powered%20by%20Claude&descAlignY=60&descSize=15" width="100%" alt="codesage" />

<p>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=anthropic&logoColor=white" alt="Claude" />
  <img src="https://img.shields.io/badge/streaming-22D3EE?style=for-the-badge" alt="Streaming" />
  <img src="https://img.shields.io/badge/License-MIT-6366F1?style=for-the-badge" alt="MIT" />
</p>

</div>

---

## 📖 Overview

**codesage** is a terminal assistant that puts Claude to work on your code: explain an unfamiliar file, hunt for bugs, review a change, or generate something new — all with **streamed** output so answers appear as they're written. All API details live in one small client module, so switching models is a single change.

## ✨ Features

- 🔍 **explain** — understand what a file does, including edge cases
- 🐛 **fix** — find real bugs and get corrected code back
- 🧐 **review** — quality review ranked most-important first
- ✨ **generate** — production-quality code from a plain-language description
- 💬 **chat** — an interactive REPL for quick questions
- ⚡ **Streaming** — tokens print live; no waiting for the full reply
- 🪶 **Tiny** — one dependency (`anthropic`), zero-config `.env` loading

## 🧰 Tech Stack

<img src="https://skillicons.dev/icons?i=python&theme=dark" alt="Python" />
&nbsp;<img src="https://img.shields.io/badge/Anthropic%20SDK-D97757?style=for-the-badge&logo=anthropic&logoColor=white" alt="Anthropic SDK" />

## 📦 Installation

```bash
git clone https://github.com/KurtGrell-cyber/codesage.git
cd codesage

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -e .
```

## ⚙️ Configuration

Copy `.env.example` to `.env` and add your key (or export `ANTHROPIC_API_KEY`):

```env
ANTHROPIC_API_KEY=sk-ant-...
CODESAGE_MODEL=claude-opus-5
```

| Variable | Description | Default |
|:---------|:------------|:--------|
| `ANTHROPIC_API_KEY` | Your Anthropic API key | — (required) |
| `CODESAGE_MODEL` | Model to use | `claude-opus-5` |

## ▶️ Usage

```bash
codesage explain path/to/file.py      # what does this do?
codesage fix path/to/file.py          # find & fix bugs
codesage review path/to/file.py       # quality review
codesage generate "a retry decorator with exponential backoff"
codesage chat                         # interactive session

# Override the model per-run
codesage --model claude-sonnet-5 explain app.py
```

Runs without installing too: `python -m codesage explain file.py`.

## 📋 Requirements

- Python 3.10+
- An [Anthropic API key](https://console.anthropic.com/)

## 🗺️ Roadmap

- [ ] `--diff` mode: pipe a git diff into `review`
- [ ] Multi-file context for whole-module explanations
- [ ] Syntax-highlighted output
- [ ] Config profiles per language

## 🤝 Contributing

Contributions welcome — fork, branch, and open a PR.

## 📄 License

Distributed under the MIT License. See [`LICENSE`](LICENSE).

---

<div align="center">
  <sub>Built with ❤️ by <a href="https://github.com/KurtGrell-cyber">Kurt Grell</a></sub>
</div>
