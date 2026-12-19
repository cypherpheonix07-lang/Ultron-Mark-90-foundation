---
title: Downloads
description: Source-based installation for ULTRON MARK 90
---

# Downloads and Distribution

ULTRON MARK 90 is currently maintained in a private GitHub repository. Public one-click installers, signed desktop binaries and public release artifacts have **not** been published for this clone.

## Install from source

You need repository access and an authenticated Git client:

```bash
git clone https://github.com/cypherpheonix07-lang/Ultron-Mark-90.git
cd Ultron-Mark-90
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser
cd frontend && npm ci && cd ..
```

Optional Rust extension build:

```bash
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser --group desktop-native
uv run maturin develop --manifest-path rust/crates/ultron-python/Cargo.toml
```

## Launch

Browser HUD:

```bash
uv run ultron gui
```

Open http://localhost:5173/ultron.

Windows desktop orb:

```powershell
.venv\Scripts\pythonw.exe -m ultron.ultron_desktop --open
```

## Build a desktop installer yourself

The Tauri project is under `frontend/src-tauri/`. Install the platform's build prerequisites, then:

```bash
cd frontend
npm ci
npm run tauri build
```

The build output is written under `frontend/src-tauri/target/release/bundle/`. A successful package build does not mean the package is signed, notarized, published or tested on every hardware configuration.

See [Installation](getting-started/installation.md) for supported setup paths and [Native Windows Setup](getting-started/windows-native.md) for Windows-specific notes.
