# Native Windows Setup

This guide covers the native Windows backend, voice assistant, desktop orb and Tauri HUD. The repository is private; Git authentication must be configured for an account that has access before cloning.

## Requirements

- Windows 10 (1809+) or Windows 11
- Python 3.11–3.13
- Git
- `uv`
- Node.js 22+ and npm 11.19.x
- Visual Studio Build Tools with the C++ workload for native Rust builds
- Stable Rust toolchain for the optional PyO3 extension
- Ollama (optional)

## 1. Clone the repository

```powershell
git clone https://github.com/cypherpheonix07-lang/Ultron-Mark-90.git
cd Ultron-Mark-90
```

## 2. Install backend and frontend dependencies

```powershell
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser
cd frontend
npm ci
cd ..
```

For the native Rust extension, add the desktop-native group and build it:

```powershell
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser --group desktop-native
uv run maturin develop --manifest-path rust/crates/ultron-python/Cargo.toml
```

## 3. Configure local inference

Install Ollama and run:

```powershell
ollama pull qwen3.5:2b
uv run ultron init --engine ollama --no-download --no-analytics --force
```

## 4. Verify and launch

```powershell
uv run ultron doctor
.venv\Scripts\pythonw.exe -m ultron.ultron_desktop --open
```

You can also double-click `Start Ultron.cmd` from the repository root.

For the browser HUD instead of the native orb:

```powershell
uv run ultron gui
```

Open http://localhost:5173/ultron.

## Security notes

The local API binds to loopback by default. Do not expose it to a LAN or the internet without adding and verifying authentication, TLS, origin restrictions, pairing, revocation and audit logging. Keep the action approval system enabled for PC-control and external operations.

## Native Windows installer

A self-contained public installer is not currently published for this private clone. The script `deploy/windows/install.ps1` is retained in the repository; review it and invoke it from an authenticated local checkout if you choose to use the automated deployment path. The manual installation above is the reference setup.

## Related guides

- [PC Voice Assistant & Agent Setup](voice-assistant.md)
- [WSL2 setup](wsl2.md)
- [General installation](installation.md)
- [Windows deployment script notes](../../deploy/windows/README.md)
