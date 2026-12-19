# ULTRON MARK 90

**A local-first, multimodal AI assistant for desktop and browser — built on the imported OpenUltron codebase.**

[![CI](https://github.com/cypherpheonix07-lang/Ultron-Mark-90/actions/workflows/ci.yml/badge.svg)](https://github.com/cypherpheonix07-lang/Ultron-Mark-90/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache%202.0-green)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%E2%80%933.13-blue)](pyproject.toml)

> **Project status:** the complete OpenUltron Git history and source tree have been imported into this private repository. The project includes a Python agent framework, voice assistant, local/cloud inference routing, tool execution and approvals, a React HUD, and a Tauri desktop shell. Run the setup and CI instructions below on the target machine before treating a particular hardware configuration as verified.

## A–Z System Directory

### A — Architecture
ULTRON MARK 90 keeps the OpenUltron architecture: a Python backend built on the OpenJarvis framework, inference-engine adapters, specialist agents, typed tools, memory/storage backends, a local API server, a React HUD, and a Tauri desktop shell. The product name is updated, while the upstream Python module and Rust-extension names are retained for compatibility.

### B — Backend and API
The backend is under `src/ultron/`. It includes the CLI, agent runtime, inference engines, memory, security, speech, server routes, channels, connectors and tools. The FastAPI server binds to loopback by default. The documented local health endpoint is `GET http://127.0.0.1:8000/health`; the server also exposes versioned routes for chat, actions, approvals, system control and related features.

### C — CLI and Configuration
The `ultron` CLI supports interactive chat, model and agent selection, tool-enabled requests, memory indexing, server startup, diagnostics, presets and scheduled tasks. Main configuration is stored outside the repository at `~/.openjarvis/config.toml`; optional provider secrets belong in `~/.openjarvis/cloud-keys.env`. Do not put keys in source files, frontend variables or Git history.

### D — Desktop App
The Windows desktop assistant includes a tray process and a floating neural orb. The Tauri frontend provides a native desktop window and settings surface. The full orb and PC-control experience is documented for Windows 10/11; the browser HUD, CLI and server are also designed to run on macOS and Linux. Native packaging and hardware-specific behavior must be tested on the machine where they will be used.

### E — Execution, Approvals and Tools
The tool system includes browser, file, clipboard, media, PC-control, reminders, calendar, email-draft, weather, search, memory and other adapters. Side-effecting actions are designed to pass approval gates before execution. Tool execution also has typed schemas, capability checks, timeouts and output limits. Digest audio is fetched through the authenticated API helper, and object URLs are cleaned up when the player unmounts. Do not disable confirmation gates for convenience.

### F — Frontend
The HUD lives in `frontend/` and uses React 19, TypeScript, Vite, Tailwind CSS, Motion, Zustand, Recharts and Lucide React. It includes chat, streaming, audio playback, microphone controls, settings, dashboards, memory browsing, agent panels and the visual orb. The package lockfile is committed; use `npm ci` for repeatable setup.

### G — Gesture Classification
A camera-independent landmark classifier has been added at `src/ultron/vision/gesture_classifier.py`. It classifies 21 supplied hand landmarks into a small set of gesture labels. It does **not** open a webcam, capture frames, request camera permission or trigger PC actions. Live camera acquisition and UI controls must be added as a separate opt-in feature. Its MIT attribution and license are recorded in `NOTICE` and `licenses/JARVIS-ULTRA-MIT.txt`.

### H — Hardware and Energy Telemetry
The framework includes host and model telemetry, energy/latency measurement, cost comparison and trace dashboards. GPU-specific metrics depend on the hardware and optional provider packages installed. A metric that is unavailable must remain unavailable; do not present simulated values as real telemetry.

### I — Inference Providers
Inference engines share a common interface. The source includes Ollama and additional local/cloud adapters such as vLLM, llama.cpp, SGLang and cloud API engines, depending on optional dependencies. OmniRoute can route requests between configured NVIDIA and OpenRouter models and a local Ollama fallback. Provider availability and free-tier limits can change; choose configured model IDs in the local routing configuration.

### J — JARVIS and Agent Orchestration
The conversational assistant layer is implemented through the Ultron server/brain and the OpenJarvis agent framework. Agent types include simple chat, tool orchestration, ReAct-style planning, code-agent integrations, research and persistent/scheduled agents. The agent loop guard limits repeated calls and helps detect tool-call cycles. The role mapping document relates the earlier NEXUS/JARVIS/FRIDAY-style concept names to the existing modules; those names are not twelve separate processes.

### K — Knowledge and Memory
Memory supports document ingestion, chunking, embeddings and retrieval. Available storage backends include SQLite/FTS5, BM25, FAISS, ColBERT and hybrid retrieval, subject to optional dependencies. Memory tools allow the assistant to work with indexed knowledge. Index only data you are authorized to use and review retention settings before storing sensitive material.

### L — Local-First Privacy
Wake-word detection and speech recognition are designed to run locally. Local Ollama inference can be used without a cloud provider. When a cloud model is configured, the chat text and any tool context sent to that provider leave the device; that is an explicit trade-off, not an offline mode. Review the provider and privacy settings before using personal or confidential information.

### M — Multimodal Input
The codebase supports audio input/output and image-bearing messages for vision-capable inference engines. Screen understanding uses a configured local vision model in the documented voice-assistant path. The separate gesture classifier accepts already-computed landmarks only. Camera and screen capture remain privacy-sensitive inputs and should be enabled only when the user deliberately starts that feature.

### N — Network Boundaries
Local services default to loopback addresses: the Ultron API uses port 8000 and OmniRoute uses port 20128. Ollama commonly uses port 11434. Keep these services on `127.0.0.1`; do not expose them to a LAN or the public internet without adding and testing authentication, TLS, origin controls, pairing, revocation and audit logging.

### O — Ollama
Ollama provides local inference and an offline fallback. The documented starter model is `qwen3.5:2b`:

```bash
ollama pull qwen3.5:2b
ollama run qwen3.5:2b "Say hi in five words"
```

You can choose another installed model through the local configuration. Model size, response speed and vision support depend on available RAM/VRAM and the model itself.

### P — Providers, Permissions and Presets
Optional cloud providers include NVIDIA and OpenRouter through OmniRoute; optional local inference uses Ollama. The repository also includes presets such as `chat-simple`, `deep-research`, `code-assistant`, `scheduled-monitor` and morning-digest variants. Tools declare capabilities and risk; external or destructive operations should remain confirmation-gated. The project retains upstream-compatible `openjarvis` configuration paths and `openjarvis_rust` extension names.

### Q — Quick Start
**Requirements:** Python 3.11–3.13, `uv`, Node.js 22+ with the project-pinned npm version, and optionally Ollama. Rust is optional unless you want to build the native extension.

```bash
git clone https://github.com/cypherpheonix07-lang/Ultron-Mark-90.git
cd Ultron-Mark-90

uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser
cd frontend && npm ci && cd ..

# Optional local model
ollama pull qwen3.5:2b

uv run ultron init --engine ollama --no-download --no-analytics --force
uv run ultron doctor
```

For the optional Rust/PyO3 extension, install the stable Rust toolchain and use:

```bash
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser --group desktop-native
```

**Launch the browser HUD:** `uv run ultron gui`, then open `http://localhost:5173/ultron`.

**Launch the Windows orb and tray app:**

```powershell
.venv\Scripts\pythonw.exe -m ultron.ultron_desktop --open
```

Or run `Start Ultron.cmd` from the repository root.

### R — Repository Layout
```text
src/ultron/             Python assistant framework, CLI, engines, agents, tools and server
frontend/               React + TypeScript HUD and Tauri desktop shell
rust/                   Rust crates, security scanners and Python bindings
configs/                Default and example configuration profiles
tests/                  Python tests for framework, agents, tools, security and integrations
docs/                   Setup guides, architecture, API, user and development documentation
deploy/                 Platform deployment and installation scripts
scripts/                Quick start, maintenance, security and build scripts
assets/                 Orb, HUD and documentation media
LICENSE, NOTICE         Apache-2.0 and required upstream attributions
licenses/               Additional license text for individually adapted modules
```

### S — Security
The source includes secret/OTP/card redaction, guardrail scanners, CSRF and DNS-rebinding defenses for local routes, action logging, approval queues, capability checks and optional Docker/Podman sandbox wrappers. Read `SECURITY-ASSESSMENT.md`, `docs/architecture/security.md` and `NOTICE`. The security assessment is a project-authored review, not an independent certification. Keep the server on loopback and review each permission before enabling PC-control or email actions.

### T — Telegram and Channels
An optional Telegram bot supports text and voice-note exchanges and is designed to restrict use to the configured chat. The wider framework includes optional channel adapters. Each integration requires its own credentials and dependencies; do not commit bot tokens, OAuth secrets, app passwords or webhook credentials.

### U — Ultron Assistant Runtime
The desktop orb, browser HUD, CLI and API are interfaces to the same assistant runtime. The runtime combines prompt/context assembly, model selection, agent loops, memory retrieval, typed tools, safety checks and action approvals. The imported OpenUltron tree contains the existing implementation; this repository is a configured clone and a curated extension, not a newly written replacement backend.

### V — Voice Pipeline
The documented pipeline combines an offline "Ultron" wake word, faster-whisper speech-to-text, voice output through Edge neural TTS or local speech options, and a visible listening/thinking/speaking state in the orb/HUD. Morning-digest audio metadata is attached to the individual streamed response that produced it; the HUD loads the protected audio through the authenticated API transport and releases its temporary object URL on cleanup. Microphone use must be initiated through the desktop/HUD permission flow. Only one listener should be active at a time to avoid duplicate responses.

### W — Web HUD and Live Events
The browser UI provides streaming chat, live transcripts, orb states, tool cards, approval notifications and system dashboards. The server uses local HTTP/WebSocket or streaming event bridges to synchronize the HUD and desktop runtime. The frontend development server defaults to local use; do not publish it as a public endpoint without a separate deployment security review.

### X — eXtensibility
The framework uses registries and common contracts for agents, tools, inference engines, memory backends, skills, connectors and channels. MCP and agent-to-agent protocols are available in the source tree. New integrations should use explicit schemas, least-privilege capabilities, bounded timeouts, test coverage and a documented data boundary.

### Y — Your Settings and Secrets
Persistent memory, user profile and agent-authored skill text files are read and written as UTF-8 so non-ASCII names and content remain portable across Windows, macOS and Linux. Keep user configuration outside the repository:
- `~/.openjarvis/config.toml` — model, agent, tools and runtime settings.
- `~/.openjarvis/cloud-keys.env` — optional provider and channel credentials.
- `~/.omniroute/.env` — optional OmniRoute encryption key and local settings.

Do not paste secrets into source files, issues, chat logs or screenshots. Restart the relevant service after changing configuration.

### Z — Zero-Loss Migration and Provenance
The destination began as an exact full-history import of OpenUltron commit `f54576a7faf7d7307f8eebf756cbeaf3ea203289` (41 commits, 2,520 tree entries at import time). Its Apache-2.0 license and upstream NOTICE are retained. A camera-free gesture classifier has been adapted from the MIT-licensed JARVIS Ultra project with its own license text and attribution.

Other candidate projects were reviewed for overlap, quality and licensing. A few Apache-2.0 fixes from the older OpenJarvis-Mark-90 fork (authenticated audio, streamed digest metadata, UTF-8 persistence and regression tests) have been adapted on top of the newer OpenUltron base. See `docs/migration/SOURCE_INTEGRATION.md`. No source repository should be deleted until the destination build, tests, provenance and a backup are verified.

---

## Run, Test and Contribute

```bash
uv run ultron doctor
uv run ultron
uv run ultron serve --host 127.0.0.1 --port 8000

# Python tests (development extras)
uv sync --extra dev
uv run pytest tests/ -q

# HUD tests
cd frontend
npm test
```

For installation details, platform-specific notes, integrations and development guidance, use the linked documents in `docs/`. The full imported OpenUltron history is preserved in this repository.

## Source and License

This repository is based on OpenUltron and OpenJarvis. The original Apache-2.0 LICENSE and NOTICE are retained. The gesture-classifier adaptation carries a separate MIT notice. Do not assume every component in a future integration shares one license; check the provenance ledger before redistributing or commercializing.

The distribution/import names `openjarvis`, `ultron` and `openjarvis_rust` remain in place where required for upstream compatibility. The product/repository identity is **ULTRON MARK 90**.
