# Speakle

Speakle is an ESP32 glove project that recognizes a small set of static hand gestures from five flex sensors.

The glove streams finger bend values over WiFi to a Python Flask server. The server runs a compact NumPy MLP, stores the latest prediction state, and serves a browser dashboard with live flex values, class probabilities, and model activations.

## What It Recognizes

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
web/        dashboard template, styles, and browser JavaScript
arduino/    ESP32 streaming and collection sketches
docs/       implementation planning and agent guidance
```

The dataset lives at `data/dataset.csv` and has no header:

```text
label,thumb,index,middle,ring,pinky
```

## Start The Project

Install Python dependencies:

```text
python -m pip install -r requirements.txt
```

Validate the dataset and train the model:

```text
python -m ml.validate_dataset
python -m ml.train
```

Start the Flask server:

```text
python -m server.app
```

Open the dashboard:

```text
http://127.0.0.1:5000/
```

Run the local API smoke check:

```text
python -m server.smoke
```

## ESP32 Firmware

There are two sketches:

```text
arduino/glove_stream/   streams live flex data to /api/data
arduino/collect/        captures labeled samples for /api/collect
```

Copy the example config for the sketch you want to upload, then edit the local `config.h` with your WiFi and server URL:

```text
cp arduino/glove_stream/config.example.h arduino/glove_stream/config.h
cp arduino/collect/config.example.h arduino/collect/config.h
```

Local `config.h` files are ignored by Git because they contain private credentials.

Compile with Arduino CLI:

```text
arduino-cli compile --fqbn esp32:esp32:esp32 arduino/glove_stream
arduino-cli compile --fqbn esp32:esp32:esp32 arduino/collect
```

Upload with the same FQBN and your board port.

## Notes

The model uses only the five flex sensors. IMU scaffolding remains in the firmware, but IMU values are not sent to the prediction API.

Saved model artifacts are committed in `models/` so the server can run immediately after setup. Retrain and commit updated artifacts after intentional dataset changes.
