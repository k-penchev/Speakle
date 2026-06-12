# Speakle

Speakle is an ESP32 glove that recognizes a small set of static hand gestures from five flex sensors.

The ESP32 sends flex readings to a Flask server over WiFi. The server runs a small NumPy MLP, keeps the latest prediction state, and serves a browser dashboard for live flex values, probabilities, and model activations.

The IMU scaffolding remains in the firmware, but gesture prediction currently uses only flex sensor values.

## Gestures

```text
0 = HELLO
1 = GOOD
2 = I_LOVE_YOU
3 = CALL_ME
4 = BYE
5 = REST
```

`REST` is the idle or no-gesture state.

## Project Layout

```text
data/       training dataset
ml/         dataset validation, scaling, MLP training, model loading
models/     saved model artifacts
server/     Flask app, API routes, live state, smoke checks
web/        browser dashboard
arduino/    ESP32 streaming and collection sketches
docs/       planning and agent guidance
```

## Dataset

The dataset is `data/dataset.csv`.

It has no header. Each row uses this order:

```text
label,thumb,index,middle,ring,pinky
```

Do not reorder labels or sensor columns. The model expects exactly five flex values and six output classes.

## Setup

Create and activate a virtual environment if you want an isolated Python install:

```text
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```text
python -m pip install -r requirements.txt
```

Validate the dataset:

```text
python -m ml.validate_dataset
```

Train the model:

```text
python -m ml.train
```

The trained artifacts are saved in `models/`:

```text
models/speakle_mlp.npz
models/metadata.json
```

## Run The Server

Start Flask:

```text
python -m server.app
```

Open the dashboard:

```text
http://127.0.0.1:5000/
```

The server listens on `0.0.0.0:5000` by default so an ESP32 on the same network can post to it.

You can override paths and host settings with environment variables:

```text
SPEAKLE_DATASET_PATH
SPEAKLE_MODEL_PATH
SPEAKLE_METADATA_PATH
SPEAKLE_HOST
SPEAKLE_PORT
```

## API

Read the latest state:

```text
GET /api/state
```

Stream live state with Server-Sent Events:

```text
GET /api/events
```

Post live flex data:

```text
POST /api/data
```

Preferred JSON:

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

Collect a labeled sample:

```text
POST /api/collect
```

```json
{
  "label": 5,
  "flex": [1234, 1234, 1234, 1234, 1234]
}
```

Retrain from the current dataset:

```text
POST /api/retrain
```

Compatibility endpoints are also available:

```text
POST /data
POST /collect
```

## Quick API Checks

Post a sample reading:

```text
curl -sS -X POST http://127.0.0.1:5000/api/data \
  -H "Content-Type: application/json" \
  -d '{"thumb":543,"index":1306,"middle":1487,"ring":1472,"pinky":1590}'
```

Post a collection sample:

```text
curl -sS -X POST http://127.0.0.1:5000/api/collect \
  -H "Content-Type: application/json" \
  -d '{"label":5,"flex":[1267,1295,1417,1498,1648]}'
```

Run the smoke check:

```text
python -m server.smoke
```

The smoke check uses temporary copies of the dataset and model artifacts, so it does not append to your real dataset.

## Firmware

There are two ESP32 sketches:

```text
arduino/glove_stream/   streams live flex data to /api/data
arduino/collect/        sends labeled samples to /api/collect
```

Create local config files from the examples:

```text
cp arduino/glove_stream/config.example.h arduino/glove_stream/config.h
cp arduino/collect/config.example.h arduino/collect/config.h
```

Edit each `config.h` with your WiFi credentials and server URL:

```text
const char* WIFI_SSID = "your-ssid";
const char* WIFI_PASSWORD = "your-password";
const char* SERVER_BASE_URL = "http://192.168.1.100:5000";
```

Use your computer's LAN IP address in `SERVER_BASE_URL`, not `127.0.0.1`, when the ESP32 is connecting over WiFi.

Local `config.h` files are ignored by Git.

Compile with Arduino CLI:

```text
arduino-cli compile --fqbn esp32:esp32:esp32 arduino/glove_stream
arduino-cli compile --fqbn esp32:esp32:esp32 arduino/collect
```

Upload with the same FQBN and your board port.

The streaming sketch posts this live shape:

```json
{
  "thumb": 1234,
  "index": 1234,
  "middle": 1234,
  "ring": 1234,
  "pinky": 1234
}
```

The collection sketch accepts serial commands `0` through `5`, reads one flex sample, and posts the selected label with the flex array.

## Validation

Before handing off changes, run:

```text
python -m ml.validate_dataset
python -m ml.train
python -m server.smoke
```

For firmware changes, also compile both sketches with Arduino CLI.

## Notes

Saved model artifacts are committed so the server can run immediately after setup.

Only retrain and commit new artifacts after intentional dataset changes.
