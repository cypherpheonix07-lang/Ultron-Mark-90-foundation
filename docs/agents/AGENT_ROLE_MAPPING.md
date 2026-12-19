# Specialist Role Mapping

The following names preserve the earlier ULTRON MARK 90 role concept while mapping each responsibility onto the imported OpenUltron modules. They are labels over existing subsystems, not twelve separate autonomous processes.

| Role | Existing implementation area | Responsibility |
|---|---|---|
| NEXUS | `ultron/agents/orchestrator.py`, agent manager and scheduler | Coordinate multi-step work and delegate tasks |
| JARVIS | `ultron/server/ultron_brain.py`, `ultron/ultron_voice.py` | Main conversation, intent and assistant response |
| FRIDAY | server system telemetry, energy and hardware modules | Explain measured device health and performance |
| EDITH | deep-research agents, retrieval and search tools | Research, browse and retrieve documents |
| KAREN | security guardrails, approval routes and capability policy | Review risks and deny unsafe actions |
| DUM-E | tool executor, Docker/Podman sandbox and approval store | Execute explicitly permitted tools |
| VISION | local vision engine and `ultron.vision.gesture_classifier` | Interpret local images or supplied gesture landmarks |
| ECHO | `ultron/speech`, wake-word runtime and TTS tools | Speech recognition, wake word and voice output |
| MNEMOSYNE | memory tools and storage backends | User-controlled persistent memory and retrieval |
| FORGE | code assistant, ReAct/OpenHands agents and code tools | Code generation, explanation and review |
| ATLAS | desktop control, browser automation and channel adapters | Desktop and paired integration boundaries |
| SENTINEL | auth middleware, secret redaction, audit/action log and Rust security crates | Identity, privacy and security monitoring |

All tool requests remain subject to the imported framework's capability and approval controls. Naming a role does not grant it extra permissions.
