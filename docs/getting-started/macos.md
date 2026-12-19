# macOS Setup

ULTRON MARK 90 runs its Python backend, CLI and browser HUD on macOS. The floating Windows orb and some PC-control tools are platform-specific and are not available in the same form on macOS.

## Prerequisites

- macOS on Intel or Apple Silicon
- Python 3.11–3.13
- Git and Xcode Command Line Tools
- `uv`
- Node.js 22+ and npm 11.19.x
- Ollama (optional)

Install Xcode Command Line Tools if needed:

```bash
xcode-select --install
```

## Install

The repository is private. Configure Git authentication for an account with access, then clone it:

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

See [PC Voice Assistant & Agent Setup](voice-assistant.md) for model-provider and speech configuration.
