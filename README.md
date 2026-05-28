# Speakle

Speakle is an ESP32 glove project for recognizing a small set of static hand gestures from five flex sensors.

The project is organized around a Python Flask server, a NumPy MLP model, a realtime browser frontend, dataset utilities, and ESP32 firmware.

## Current Status

The core workflow is in place:

```text
ESP32 flex sensors -> Flask API -> NumPy MLP -> realtime browser dashboard
```

Planning and phase sequencing live in `docs/planning/`.

## Gesture Labels

```text
0 = HELLO
1 = GOOD
2 = I_LOVE_YOU
3 = CALL_ME
4 = BYE
5 = REST
```

`REST` is the idle or no-gesture state.

## Dataset

`dataset.csv` has no header.

```text
label,thumb,index,middle,ring,pinky
```

## Project Structure

```text
server/
ml/
models/
web/
arduino/
docs/planning/
```

## Setup

Create and activate a Python environment if needed, then install dependencies:

```text
python -m pip install -r requirements.txt
```

## Dataset Validation

Validate `dataset.csv` before training:

```text
python -m ml.validate_dataset
```

Expected labels:

```text
0 HELLO
1 GOOD
2 I_LOVE_YOU
3 CALL_ME
4 BYE
5 REST
```

## Train The Model

Train the NumPy MLP and write model artifacts into `models/`:

```text
python -m ml.train
```

The command prints final train accuracy, reloads the saved model, and predicts one sample from each label.

## Run The Server

Start Flask:

```text
python -m server.app
```

Open the dashboard:

```text
http://127.0.0.1:5000/
```

The server exposes:

```text
GET /api/state
GET /api/events
POST /api/data
POST /api/collect
POST /api/retrain
POST /data
POST /collect
```

## Manual API Checks

Post live flex data:

```text
curl -sS -X POST http://127.0.0.1:5000/api/data \
  -H 'Content-Type: application/json' \
  -d '{"thumb":543,"index":1306,"middle":1487,"ring":1472,"pinky":1590}'
```

Compatibility live payload:

```text
curl -sS -X POST http://127.0.0.1:5000/data \
  -H 'Content-Type: application/json' \
  -d '{"flex":[1270,1293,1422,1495,1649]}'
```

Collect a labeled sample:

```text
curl -sS -X POST http://127.0.0.1:5000/api/collect \
  -H 'Content-Type: application/json' \
  -d '{"label":5,"flex":[1270,1293,1422,1495,1649]}'
```

Retrain after collection:

```text
curl -sS -X POST http://127.0.0.1:5000/api/retrain
```

Read current state:

```text
curl -sS http://127.0.0.1:5000/api/state
```

Run the local API smoke checks without changing tracked data:

```text
python -m server.smoke
```

Representative samples from the current dataset:

```text
HELLO       {"thumb":543,"index":1306,"middle":1487,"ring":1472,"pinky":1590}
GOOD        {"thumb":618,"index":882,"middle":1393,"ring":1504,"pinky":1584}
I_LOVE_YOU  {"thumb":1319,"index":1337,"middle":1351,"ring":1301,"pinky":1429}
CALL_ME     {"thumb":1391,"index":912,"middle":1267,"ring":1083,"pinky":1498}
BYE         {"thumb":496,"index":796,"middle":1018,"ring":1051,"pinky":1039}
REST        {"thumb":1267,"index":1295,"middle":1417,"ring":1498,"pinky":1648}
```

## Firmware Config

Copy the matching example config before uploading a sketch:

```text
cp arduino/glove_stream/config.example.h arduino/glove_stream/config.h
cp arduino/collect/config.example.h arduino/collect/config.h
```

Edit each local `config.h`:

```cpp
const char* WIFI_SSID = "your-ssid";
const char* WIFI_PASSWORD = "your-password";
const char* SERVER_BASE_URL = "http://192.168.1.100:5000";
```

Keep `config.h` local because it contains private WiFi credentials.

Local firmware `config.h` files are ignored by Git.

## Firmware Build And Upload

Compile the streaming sketch:

```text
arduino-cli compile --fqbn esp32:esp32:esp32 arduino/glove_stream
```

Upload the streaming sketch:

```text
arduino-cli upload -p /dev/ttyUSB0 --fqbn esp32:esp32:esp32 arduino/glove_stream
```

Compile the collection sketch:

```text
arduino-cli compile --fqbn esp32:esp32:esp32 arduino/collect
```

Upload the collection sketch:

```text
arduino-cli upload -p /dev/ttyUSB0 --fqbn esp32:esp32:esp32 arduino/collect
```

The streaming sketch posts flex-only live data to `/api/data`.

The collection sketch reads serial commands `0` through `5`, captures one sample, and posts it to `/api/collect`.

## Artifact Policy

`models/speakle_mlp.npz` and `models/metadata.json` are committed so the Flask server can start immediately after setup.

Run `python -m ml.train` after intentional dataset changes and commit the updated artifacts with that dataset change.

## Legacy Cleanup

The old `implementation-phases/` planning folder is obsolete. Use `docs/planning/` for active implementation guidance.

The old root-level `collect.ino` sketch is obsolete. Firmware belongs under `arduino/glove_stream/` and `arduino/collect/`.

## Integration Loop

1. Run `python -m ml.validate_dataset`
2. Run `python -m ml.train`
3. Run `python -m server.app`
4. Open `http://127.0.0.1:5000/`
5. Post manual samples to `/api/data`
6. Confirm the dashboard updates flex bars, prediction, probabilities, activations, and timeline
7. Upload `arduino/glove_stream` and confirm `/api/state` updates from ESP32 data
8. Upload `arduino/collect` when collecting new samples
9. Send serial labels `0` through `5` for collection
10. Run `POST /api/retrain` after collecting new rows
