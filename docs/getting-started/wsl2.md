# WSL2 Setup

WSL2 provides a Linux environment on Windows for the ULTRON MARK 90 CLI, API and browser HUD. The full Windows desktop orb and native PC-control integrations are better tested in native Windows.

## 1. Install WSL2

From an elevated PowerShell:

```powershell
wsl --install -d Ubuntu-24.04
```

Open the Ubuntu terminal after setup completes.

## 2. Install prerequisites

Install Git, curl and build tools using apt, then install Python 3.11–3.13, `uv`, Node.js 22+ and npm 11.19.x. Install Ollama in the environment where you intend to run local models.

## 3. Clone and install

The repository is private. Configure Git authentication in the WSL environment for an account with access:

```bash
git clone https://github.com/cypherpheonix07-lang/Ultron-Mark-90.git
cd Ultron-Mark-90
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser
cd frontend && npm ci && cd ..
```

## 4. Run

```bash
ollama pull qwen3.5:2b
uv run ultron init --engine ollama --no-download --no-analytics --force
uv run ultron doctor
uv run ultron gui
```

Open http://localhost:5173/ultron from Windows.

Models and configuration are stored in the WSL Linux filesystem under the Linux user's home directory. See [PC Voice Assistant & Agent Setup](voice-assistant.md) for more details.
