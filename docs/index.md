---
title: ULTRON MARK 90
description: Local-first multimodal AI assistant for desktop and browser
search:
  boost: 2
hide:
  - navigation
---

# ULTRON MARK 90

<p class="hero-tagline">
A local-first multimodal AI assistant with voice, a desktop neural orb, browser HUD,
agent orchestration, local/cloud model routing, memory and permissioned tools.
</p>

<div class="grid cards" markdown>

-   :material-microphone:{ .lg .middle } **Voice-first assistant**

    ---

    Offline wake-word detection, local speech recognition, speech output and a desktop orb/HUD.

    [:octicons-arrow-right-24: PC Voice Assistant Setup](getting-started/voice-assistant.md)

-   :material-robot:{ .lg .middle } **Composable agent framework**

    ---

    OpenJarvis-derived agents, inference engines, tools, memory backends, skills, connectors and learning/evaluation primitives.

    [:octicons-arrow-right-24: Architecture](architecture/overview.md)

-   :material-shield-check:{ .lg .middle } **Local-first safety**

    ---

    Loopback defaults, secret redaction, guardrails, action logging and explicit approval gates for side effects.

    [:octicons-arrow-right-24: Security architecture](architecture/security.md)

</div>

---

## What ULTRON can do

| Area | Included subsystems |
|---|---|
| Voice | Local wake word, speech-to-text, speech output, listener coordination |
| Desktop | Windows tray, floating neural orb, system and application tools |
| HUD | React/TypeScript chat, streaming, orb states, settings, telemetry and memory/agent panels |
| Models | Ollama local inference, optional cloud engines and OmniRoute routing |
| Agents | Simple chat, orchestration, ReAct, code agents, research and scheduled agents |
| Tools | Browser, files, clipboard, system utilities, reminders, search and integrations |
| Memory | SQLite/FTS5, BM25, vector and hybrid backends when dependencies are installed |
| Security | Secret redaction, guardrails, approval queue, local API origin/host validation and audit logging |

Optional providers, integrations and desktop permissions require setup. Review the privacy and security information before connecting personal accounts or enabling PC actions.

---

## Get started

The repository is private. Make sure your Git client is authenticated with an account that has access, then clone the source:

```bash
git clone https://github.com/cypherpheonix07-lang/Ultron-Mark-90.git
cd Ultron-Mark-90
uv sync --locked --extra desktop --extra voice --extra ultron-desktop --extra browser
cd frontend && npm ci && cd ..
```

Optional local model setup:

```bash
ollama pull qwen3.5:2b
uv run ultron init --engine ollama --no-download --no-analytics --force
uv run ultron doctor
```

Launch the browser HUD:

```bash
uv run ultron gui
```

Open http://localhost:5173/ultron.

For the native Windows orb, use:

```powershell
.venv\Scripts\pythonw.exe -m ultron.ultron_desktop --open
```

See [Installation](getting-started/installation.md) and [PC Voice Assistant & Agent Setup](getting-started/voice-assistant.md) for complete steps.

---

## Architecture at a glance

ULTRON MARK 90 retains the imported OpenUltron/OpenJarvis five-primitive framework:

1. **Intelligence** — model catalog, model identity and hardware-aware model selection.
2. **Engine** — common inference interface for Ollama, cloud APIs and supported local inference runtimes.
3. **Agents** — pluggable agents for simple chat, tool orchestration, research and persistent workflows.
4. **Tools and Memory** — permissioned tool adapters, local knowledge storage, document ingestion and retrieval.
5. **Learning** — traces, evaluation and policies that can improve routing and agent configurations.

The assistant voice/HUD layer builds on top of those framework primitives. See [Architecture Overview](architecture/overview.md) and [Specialist Role Mapping](agents/AGENT_ROLE_MAPPING.md).

---

## Documentation

<div class="grid cards" markdown>

-   **[Getting Started](getting-started/installation.md)**

    ---

    Install the backend, frontend, local model and voice assistant.

-   **[User Guide](user-guide/cli.md)**

    ---

    CLI, Python SDK, agents, memory, tools, integrations and telemetry.

-   **[Architecture](architecture/overview.md)**

    ---

    Framework primitives, registries, inference, agents, memory and learning.

-   **[API Reference](api-reference/ultron/index.md)**

    ---

    API and module documentation generated from the source tree.

-   **[Security](architecture/security.md)**

    ---

    Guardrails, secret redaction, approval gates and local-service boundaries.

-   **[Development](development/contributing.md)**

    ---

    Contributing, extension patterns, tests and project maintenance.

</div>

---

## Provenance and credits

ULTRON MARK 90 is a derivative of **OpenUltron**, which itself builds on **[OpenJarvis](https://github.com/open-jarvis/OpenJarvis)**. The imported Apache-2.0 LICENSE, upstream NOTICE and full imported Git history are retained in this repository.

OpenJarvis is developed by the OpenJarvis authors at Stanford's Hazy Research and Scaling Intelligence Lab as part of the Intelligence Per Watt research initiative. See the [OpenJarvis project](https://openjarvis.stanford.edu/) and the paper [OpenJarvis: Personal AI, On Personal Devices](https://arxiv.org/abs/2605.17172).

The upstream OpenUltron voice, HUD, tool and desktop implementation is retained in the imported source tree. An additional camera-independent gesture-classification adaptation is separately attributed in `NOTICE` and `licenses/JARVIS-ULTRA-MIT.txt`.

ULTRON MARK 90 is an independent project and is not affiliated with or endorsed by the OpenJarvis authors, Stanford University, NVIDIA, OpenRouter or OmniRoute.

## Research citation

If you use the OpenJarvis framework in research, cite the original paper:

```bibtex
@misc{saadfalcon2026openjarvispersonalaipersonal,
  title={OpenJarvis: Personal AI, On Personal Devices},
  author={Jon Saad-Falcon and Avanika Narayan and Robby Manihani and Tanvir Bhathal and Herumb Shandilya and Hakki Orhun Akengin and Gabriel Bo and Andrew Park and Matthew Hart and Caia Costello and Chuan Li and Christopher Ré and Azalia Mirhoseini},
  year={2026},
  eprint={2605.17172},
  archivePrefix={arXiv},
  primaryClass={cs.LG},
  url={https://arxiv.org/abs/2605.17172}
}
```

## Distribution status

The repository is private. Public GitHub Pages documentation, signed desktop installers and public release artifacts have not been published for this clone. Build from source using the guides above.
