# Linux Setup

ULTRON MARK 90 supports the Python backend, CLI and browser HUD on Linux. Device-control and audio features depend on your distribution, desktop environment and optional packages.

## Prerequisites

- A supported Linux distribution
- Python 3.11–3.13
- Git, curl and build tools
- `uv`
- Node.js 22+ and npm 11.19.x
- Ollama (optional)
- Rust (optional, for the native extension)

Install Git and curl using your distribution package manager if needed.

## Install

The repository is private. Configure Git authentication for an account with access, then run:

```bash
git clone https://github.com/cypherpheonix07-lang/Ultron-Mark-90.git
cd Ultron-Mark-90
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser
cd frontend && npm ci && cd ..
```

Optional local inference:

```bash
ollama pull qwen3.5:2b
uv run ultron init --engine ollama --no-download --no-analytics --force
```

## Run

```bash
uv run ultron doctor
uv run ultron gui
```

Open http://localhost:5173/ultron.

For model routing and voice setup, see [PC Voice Assistant & Agent Setup](voice-assistant.md).
