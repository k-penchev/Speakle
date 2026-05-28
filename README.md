# Speakle

Speakle is an ESP32 glove project for recognizing a small set of static hand gestures from five flex sensors.

The project is organized around a Python Flask server, a NumPy MLP model, a realtime browser frontend, dataset utilities, and ESP32 firmware.

## Current Status

The project is being rebuilt using the strict planning system in `docs/planning/`.

Start new work by reading:

```text
AGENTS.md
docs/planning/README.md
the active phase file in docs/planning/phases/
the relevant role guide in docs/planning/agents/
```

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

## Planned Structure

```text
server/
ml/
models/
web/
arduino/
docs/planning/
```

## Development

Install dependencies:

```text
python -m pip install -r requirements.txt
```

Implementation commands will be added as each phase is completed.
