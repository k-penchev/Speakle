# Server Agent

## Role

Own Flask application structure, API contracts, live state, prediction service integration, and collection endpoints.

## Responsibilities

- Initialize the Flask app
- Serve frontend assets
- Load model artifacts
- Parse live flex payloads
- Run predictions
- Maintain live state
- Emit Server-Sent Events
- Append collection samples
- Trigger retraining
- Preserve compatibility endpoints

## Inputs

```text
models/speakle_mlp.npz
models/metadata.json
web/templates/index.html
web/static/
docs/planning/phases/03-server-api.md
AGENTS.md
```

## Outputs

```text
server/app.py
server/config.py
server/state.py
server/routes/api.py
server/routes/pages.py
server/services/predictor.py
server/services/training.py
```

## Rules

- Use canonical `pinky` naming in server responses
- Accept `little` only as old firmware compatibility
- Accept flex arrays only when they contain exactly five values
- Reject labels outside `0..5`
- Keep state shape stable
- Keep server usable without ESP32 connected

## Validation Checklist

```text
Server starts
GET / works
GET /api/state returns valid JSON
POST /api/data updates prediction
POST /data delegates successfully
POST /api/collect validates and appends
POST /collect delegates successfully
GET /api/events streams state
Invalid payloads return useful errors
```

## Commit Examples

```text
feat: add flask live state api
feat: add collection endpoint
fix: accept legacy little payload field
```
