# Phase 3: Server API

## Goal

Build the Flask server that serves the frontend, receives ESP32 data, runs prediction, stores live state, and exposes browser APIs.

## Scope

- Initialize Flask app
- Load saved model at startup
- Maintain live state
- Accept live flex readings
- Accept labeled collection samples
- Append valid collection samples to `data/dataset.csv`
- Provide retraining endpoint
- Serve frontend files
- Provide Server-Sent Events
- Provide compatibility endpoints

## Out of Scope

- Frontend polish
- Firmware rewrite
- Model architecture changes
- Dataset relabeling

## Owned Files

```text
server/app.py
server/config.py
server/state.py
server/routes/api.py
server/routes/pages.py
server/services/predictor.py
server/services/training.py
```

## Required Endpoints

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

## Live State Shape

```json
{
  "connected": true,
  "updated_at": 0,
  "raw_flex": [0, 0, 0, 0, 0],
  "normalized_flex": [0, 0, 0, 0, 0],
  "prediction": {
    "label": 5,
    "name": "REST",
    "confidence": 0.0
  },
  "probabilities": [],
  "activations": []
}
```

## Payload Rules

Preferred live payload:

```json
{
  "thumb": 1234,
  "index": 1234,
  "middle": 1234,
  "ring": 1234,
  "pinky": 1234
}
```

Accepted live payload:

```json
{
  "flex": [1234, 1234, 1234, 1234, 1234]
}
```

Compatibility:

- Accept `little` as an alias for `pinky` only for old firmware compatibility
- Emit canonical `pinky` naming in server-owned responses

## Collection Rules

- Accept labels `0..5`
- Accept exactly five flex values
- Append rows in dataset order
- Preserve no-header CSV format
- Return useful JSON status

## Validation

Run:

```text
python -m server.app
```

Exercise:

```text
GET /api/state
POST /api/data
POST /data
POST /api/collect
POST /collect
```

Confirm:

- Server starts without ESP32
- Model loads
- State JSON matches contract
- Prediction updates after live data
- Collection endpoint appends valid data only
- Invalid payloads return clear errors
- SSE emits state updates

## Commit

Recommended commits:

```text
feat: add flask live state api
feat: add collection and retraining endpoints
```

## Exit Criteria

- Browser and firmware have stable API contracts
- Server can run independently
- Live predictions are available through state and events
