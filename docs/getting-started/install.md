# Installation Reference

This repository is private. You need GitHub access and an authenticated Git client. The project does not currently publish public one-line installers, GitHub Pages installation scripts or prebuilt desktop releases for this clone.

## Clone and install

```bash
git clone https://github.com/cypherpheonix07-lang/Ultron-Mark-90.git
cd Ultron-Mark-90
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser
cd frontend && npm ci && cd ..
```

For the optional Rust extension, install Rust stable and run:

```bash
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser --group desktop-native
uv run maturin develop --manifest-path rust/crates/ultron-python/Cargo.toml
```

## Start the assistant

```bash
ollama pull qwen3.5:2b
uv run ultron init --engine ollama --no-download --no-analytics --force
uv run ultron doctor
uv run ultron gui
```

Open http://localhost:5173/ultron.

## Platform guides

- [macOS](macos.md)
- [Linux](linux.md)
- [WSL2](wsl2.md)
- [Native Windows](windows-native.md)
- [Full PC voice assistant and agent setup](voice-assistant.md)

## Automated installer scripts

The repository retains upstream installer scripts under `scripts/install/` and `deploy/windows/`. They should be reviewed and invoked from an authenticated checkout. Do not pipe an unauthenticated public Pages URL into a shell: this private clone does not host such an installer endpoint.
