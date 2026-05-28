# Speakle Planning

## Purpose

This folder is the implementation planning source for Speakle.

Use it together with `AGENTS.md` to build the project in a strict, reviewable sequence.

## Planning Rules

- Work one phase at a time
- Read `AGENTS.md` before every phase
- Read the active phase before editing
- Keep each phase within its declared scope
- Validate each phase before moving forward
- Keep changes commit-ready
- Use Conventional Commits for completed feature slices
- Do not recreate legacy planning in `implementation-phases/`

## Phase Order

1. [Foundation and Structure](./phases/01-foundation-and-structure.md)
2. [Dataset and Model](./phases/02-dataset-and-model.md)
3. [Server API](./phases/03-server-api.md)
4. [Realtime Frontend](./phases/04-realtime-frontend.md)
5. [ESP32 Firmware](./phases/05-esp32-firmware.md)
6. [Integration Workflow](./phases/06-integration-workflow.md)
7. [Hardening and Release](./phases/07-hardening-and-release.md)
8. [Legacy Cleanup](./phases/08-legacy-cleanup.md)

## Local Agent Guides

- [Project Orchestrator](./agents/project-orchestrator.md)
- [Model Agent](./agents/model-agent.md)
- [Server Agent](./agents/server-agent.md)
- [Frontend Agent](./agents/frontend-agent.md)
- [Firmware Agent](./agents/firmware-agent.md)
- [Review Agent](./agents/review-agent.md)

## Commit Policy

Commit after each coherent feature or phase checkpoint that passes validation.

Use Conventional Commits:

```text
docs: add strict implementation planning
feat: add dataset loader and validator
feat: add numpy mlp training
feat: add flask live state api
feat: add realtime dashboard
feat: add esp32 streaming sketch
fix: align firmware payload with api contract
test: add api endpoint smoke checks
refactor: split firmware config from sketches
chore: remove legacy implementation phase docs
```

Commit rules:

- One concern per commit
- No private credentials
- No unrelated formatting churn
- No legacy cleanup mixed with feature implementation
- Include validation notes when they help future maintainers

## Phase Gate Template

Each phase should answer:

```text
What is the goal?
What is in scope?
What is out of scope?
Which files are owned?
Which contracts must remain stable?
How is the phase validated?
What commit should close the phase?
```

## Definition of Done

The project is done when:

- The model trains from `data/dataset.csv`
- The server loads the saved model
- The ESP32 streams flex data to the server
- The frontend shows live flex values, predictions, probabilities, and activations
- Collection endpoints append valid labeled samples
- `REST` is treated as idle
- IMU scaffolding remains present but out of prediction payloads
- Documentation matches actual commands
- Implementation code contains no comments
- Legacy planning has been removed after approval
