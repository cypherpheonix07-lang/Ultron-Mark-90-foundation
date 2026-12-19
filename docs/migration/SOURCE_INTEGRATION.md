# Source Integration and Provenance Ledger

## Base import

The destination was created with GitHub's full repository importer from the user's OpenUltron repository. The imported destination was verified against the source before any reconfiguration:

- Source repository at import: `cypherpheonix07-lang/OpenUltron`
- Source commit: `f54576a7faf7d7307f8eebf756cbeaf3ea203289`
- Imported commit: `f54576a7faf7d7307f8eebf756cbeaf3ea203289`
- Commit tree SHA: identical on source and destination (`62d54be5465c2ca64c08fd856b82efd18d41868f`)
- Tree entries at import: 2,520
- Git history: 41 commits on `main`
- Destination visibility: private

The full OpenUltron history and tree were imported rather than re-created file by file. The source's Apache-2.0 `LICENSE` and original `NOTICE` are retained.

OpenUltron itself is built on OpenJarvis. The inherited OpenJarvis agent, engine, tool, memory, skills, eval, Rust and CLI code is already part of the imported source. `OpenJarvis-Mark-90` is a closely related fork/reference and was not copied a second time.

## Candidate repository decisions

| Candidate | License / provenance result | Integration decision |
|---|---|---|
| OpenUltron | Apache-2.0; complete source and 41-commit history imported | **Base codebase.** Retain the full source, tests, UI, desktop shell, Rust crates, docs, LICENSE and NOTICE. |
| OpenJarvis-Mark-90 | Apache-2.0; older OpenJarvis-derived implementation | **Focused improvements adapted:** authenticated audio loading and cleanup, per-response SSE audio metadata and tests, explicit UTF-8 persistence for memory/profile/skills and tests, plus URL-origin security regressions. The older full framework tree was not copied over newer OpenUltron. See NOTICE. |
| Jarvis-Mark-52 | CC BY-NC 4.0 | **Not copied.** It contains useful concepts but also a monolithic assistant, partial process isolation and security-sensitive dashboard code. A non-commercial restriction would also need to remain explicit for any future component. |
| JARVIS-ULTRA-AI-VERSION | MIT; upstream gesture file authored by rajkishorbgp | **Narrow adaptation included.** Landmark classification has been separated from camera capture, with a dedicated MIT license file and attribution. The upstream command executor and partial plugin process wrapper were not imported. |
| stark-ai-companion | No root license file found during review | **No source code copied.** Multi-specialist role ideas are mapped to existing OpenUltron agent/security modules in documentation only. |
| NOVA-AI-ASSISSTENT | No root license file found during review | **No source code copied.** Its inspected assistant router contained mock/incomplete actions and hardcoded placeholder destinations; equivalent responsibilities are already covered by the imported runtime. |
| JERRY-AI- | Very large nested repository tree with multiple embedded projects and separate licenses | **No bulk copy.** The repository contains third-party projects with distinct terms; each would need an independent component-level license and provenance review. |
| AI-GEEKS | MIT | **Kept separate as requested.** Its 3D/scroll experience overlaps with the imported HUD; no project code is copied in this phase. |
| AI-RESUME-ANALYSER | No root license file found during review | **Kept separate as requested.** It is a separate document/resume application and its inspected ML parser returned mock data. |
| AI-BASED-ATTENDANCE-SYSTEM-USING-FACE-RECOGNITION-WITH-ACTIVE-AND-PASSIVE-DETECTION | No root license file found during review | **Kept separate as requested.** It is a separate attendance/biometric product, not part of the personal assistant core. |

## Why this is a curated merge

The goal is a coherent assistant, not a directory dump of overlapping applications. OpenUltron already contains the shared OpenJarvis framework, voice stack, HUD, API server, model routing, memory, tools, approvals and desktop shell. Copying duplicate forks would create conflicting package versions, duplicate registries, duplicate UI stacks and competing application entrypoints.

Source without a clear license is not automatically public-domain or Apache-licensed. A nested monorepo may also contain third-party code whose license differs from its root project. Such code remains excluded until its rights are documented.

## Adapted MIT gesture component

- Upstream: `JARVIS-ULTRA-AI-VERSION`
- Upstream path: `packages/core/src/jarvis_core/multimodal/gesture_inference.py`
- Upstream commit: `ba509ed86ebec5c288333fa4e4bf84325498947a`
- Copyright: (c) 2023 rajkishorbgp
- License: MIT
- Destination: `src/ultron/vision/gesture_classifier.py`
- Tests: `tests/test_gesture_classifier.py`

The adaptation accepts a 21-point landmark sequence only. It does not access a camera, microphone, screen, or device-control API. Live capture and action binding remain separate opt-in work.

## Preservation / deletion gate

The OpenUltron source was left unchanged during import. The old foundation repository is retained separately as a private backup. The other source repositories must remain intact until the selected integrations are accounted for, the destination's tests and build are green, a backup of the destination has been verified, and the repository owner decides to proceed with the requested cleanup.

No original repository is deleted by this integration commit.
