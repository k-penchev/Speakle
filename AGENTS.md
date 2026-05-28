# Speakle Agent Orchestrator

## Purpose

This file is the top-level operating contract for every agent or human working on Speakle.

Speakle is an ESP32 glove project that recognizes a small set of static hand gestures from five flex sensors. The glove also has an IMU, but current gesture prediction uses only flex sensor values.

All implementation work must follow this file first, then the planning documents in `docs/planning/`.

## Source of Truth Order

When instructions conflict, use this priority order:

1. Explicit user request in the current conversation
2. `AGENTS.md`
3. `docs/planning/README.md`
4. The active phase document in `docs/planning/phases/`
5. The relevant local agent document in `docs/planning/agents/`
6. Existing code patterns

Do not follow outdated implementation plans when a newer planning document exists.

## Product Scope

The system must:

- Read five flex sensors from an ESP32 glove
- Send flex readings from ESP32 to a Python server over WiFi HTTP
- Train and run a small NumPy MLP from `data/dataset.csv`
- Serve a browser UI for live visualization
- Show live flex values, prediction, probabilities, and model activations
- Support collection of labeled samples from the ESP32
- Treat `REST` as the idle or no-gesture state

The system must not:

- Use IMU values as model inputs
- Change dataset label meanings
- Hardcode private WiFi credentials in sketches
- Add heavyweight ML frameworks
- Mix server, model, frontend, dataset, and firmware responsibilities

## Hardware Contract

Board:

```text
ESP32
```

Flex sensor order:

```text
thumb, index, middle, ring, pinky
```

Current flex pins:

```text
thumb = 39
index = 34
middle = 35
ring = 32
pinky = 33
```

Communication:

```text
ESP32 -> WiFi HTTP -> Python server
```

IMU support must remain present in the Arduino project structure, but prediction data remains flex-only until the user explicitly changes that direction.

## Dataset Contract

`data/dataset.csv` has no header.

Format:

```text
label,thumb,index,middle,ring,pinky
```

Labels:

```text
0 = HELLO
1 = GOOD
2 = I_LOVE_YOU
3 = CALL_ME
4 = BYE
5 = REST
```

Rules:

- Do not reorder labels
- Do not rename labels
- Do not remove `REST`
- Do not add headers to `data/dataset.csv`
- Do not modify dataset rows unless the user explicitly asks for dataset work
- Validate malformed rows before training

## Target Structure

The implementation should converge on this structure:

```text
Speakle/
  AGENTS.md
  README.md
  data/
    dataset.csv
  requirements.txt
  docs/
    planning/
      README.md
      phases/
      agents/
  server/
    app.py
    config.py
    state.py
    routes/
      api.py
      pages.py
    services/
      predictor.py
      training.py
  ml/
    dataset.py
    scaler.py
    mlp.py
    model_io.py
    train.py
    validate_dataset.py
  models/
    speakle_mlp.npz
    metadata.json
  web/
    templates/
      index.html
    static/
      css/
        app.css
      js/
        api.js
        app.js
        charts.js
        mlp_view.js
  arduino/
    glove_stream/
      glove_stream.ino
      config.example.h
      config.h
    collect/
      collect.ino
      config.example.h
      config.h
```

Private `config.h` files may exist locally, but examples must use placeholder credentials.

## Architecture Boundaries

Model code belongs in `ml/`.

Server code belongs in `server/`.

Frontend code belongs in `web/`.

Firmware code belongs in `arduino/`.

Generated model artifacts belong in `models/`.

Planning belongs in `docs/planning/`.

Do not place new implementation files at the project root unless they are root-level project files such as `README.md`, `requirements.txt`, or `AGENTS.md`.

## Python Server Requirements

The Python server must:

- Serve the frontend
- Load the saved NumPy MLP at startup
- Receive live flex data from the ESP32
- Run real-time prediction
- Expose live state to the frontend
- Expose probabilities and activations for visualization
- Support data collection endpoints
- Support retraining from the current dataset
- Keep compatibility endpoints for older firmware where useful

Required endpoints:

```text
GET /
GET /api/state
GET /api/events
POST /api/data
POST /api/collect
POST /api/retrain
POST /data
POST /collect
```

Preferred live data JSON:

```json
{
  "thumb": 1234,
  "index": 1234,
  "middle": 1234,
  "ring": 1234,
  "pinky": 1234
}
```

Accepted alternate JSON:

```json
{
  "flex": [1234, 1234, 1234, 1234, 1234]
}
```

Collection JSON:

```json
{
  "label": 0,
  "flex": [1234, 1234, 1234, 1234, 1234]
}
```

## Model Requirements

Use a compact MLP implemented with NumPy.

Inputs:

```text
5 flex values
```

Outputs:

```text
6 classes
```

The forward pass must expose:

```text
normalized_input
hidden_layers
logits
probabilities
predicted_label
predicted_name
confidence
```

Training must:

- Be deterministic
- Shuffle samples
- Use cross-entropy loss
- Use softmax output
- Save model parameters
- Save metadata
- Print final accuracy
- Avoid external ML frameworks

## Frontend Requirements

The frontend must:

- Show live flex sensor visualization
- Show the current gesture prediction
- Show `REST` as the idle state
- Show class probability bars
- Show an MLP-style visualization using real activation data
- Show recent prediction history
- Show connection state
- Use Server-Sent Events with polling fallback

The frontend must not be a marketing landing page.

## Arduino Requirements

The Arduino code must:

- Be split into separate streaming and collection sketches
- Put WiFi credentials and server URL in `config.h`
- Provide `config.example.h`
- Preserve flex sensor order
- Stream only flex values for prediction
- Keep IMU initialization and update scaffolding present
- Exclude IMU values from model payloads
- Keep serial output concise

## Code Rules

- Code files must contain zero comments
- Keep files small and purpose-specific
- Prefer explicit names over clever abstractions
- Follow existing project naming unless a planning document establishes a cleaner convention
- Do not add unrelated refactors while implementing a phase
- Do not hardcode private credentials
- Do not change dataset label meanings
- Do not use the IMU as a model input until explicitly requested
- Keep generated artifacts in their designated folders

The zero-comment rule applies to implementation code. Markdown planning and documentation may use normal prose.

## Planning Workflow

All implementation must follow `docs/planning/README.md`.

Work phase by phase:

1. Read this file
2. Read `docs/planning/README.md`
3. Read the active phase document
4. Read relevant local agent guidance
5. Inspect existing files before editing
6. Implement only the active phase scope
7. Run the phase validation
8. Record completion notes if requested
9. Commit the feature-sized change

Do not skip phase validation unless the user explicitly asks to move faster and accept risk.

## Local Agent Roles

Local agent role documents live in `docs/planning/agents/`.

Use them as focused guidance for:

- Project orchestration
- Model and dataset work
- Server API work
- Frontend work
- Firmware work
- Review and validation

Agents are role guides, not separate repositories or runtime dependencies.

## Commit Discipline

Make regular per-feature commits after each coherent change passes its validation.

Use Conventional Commits:

```text
feat: add numpy mlp training pipeline
fix: accept pinky field in live payloads
docs: add frontend planning phase
refactor: split firmware sketches
test: add dataset validation command
chore: update project structure
```

Rules:

- Commit only related changes together
- Prefer small commits at phase boundaries or feature boundaries
- Do not mix formatting, refactors, and behavior changes unless required
- Do not commit private `config.h` credentials
- Mention validation in the commit body when useful
- If the user does not ask for commits yet, prepare work in commit-ready chunks

## Validation Standards

Each phase must define its own validation.

Minimum project-level validation before handoff:

- Dataset validation passes
- Model training succeeds
- Model artifacts load successfully
- Server starts
- `/api/state` returns valid JSON
- `/api/data` accepts test flex values
- `/api/collect` accepts labeled samples
- Frontend reflects server state
- Firmware payload shape matches server expectations
- No implementation code contains comments
- Private credentials are not present in committed examples

## Legacy Planning

The old `implementation-phases/` folder has been removed.

Do not recreate it.

Use `docs/planning/` for new work.
