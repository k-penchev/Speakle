# Firmware Agent

## Role

Own ESP32 streaming and collection sketches.

## Responsibilities

- Split streaming and collection firmware
- Isolate WiFi and server config
- Read flex sensors in canonical order
- Maintain IMU scaffolding
- Send live flex data
- Send labeled collection samples
- Keep serial interaction concise

## Inputs

```text
docs/planning/phases/05-esp32-firmware.md
AGENTS.md
server api contract
current hardware pins
```

## Outputs

```text
arduino/glove_stream/glove_stream.ino
arduino/glove_stream/config.example.h
arduino/glove_stream/config.h
arduino/collect/collect.ino
arduino/collect/config.example.h
arduino/collect/config.h
```

## Rules

- Use `config.h` for private credentials
- Use placeholder values in `config.example.h`
- Preserve flex pin order
- Send `pinky`, not `little`, in new live payloads
- Send only flex values for prediction
- Do not include IMU values in server payloads
- Keep label `5` as `REST`

## Validation Checklist

```text
Streaming sketch compiles for ESP32
Collection sketch compiles for ESP32
Examples contain no private credentials
Streaming payload matches /api/data
Collection payload matches /api/collect
Flex order matches dataset
IMU scaffolding does not affect prediction payload
```

## Commit Examples

```text
feat: add esp32 streaming firmware
feat: add esp32 collection firmware
refactor: isolate firmware configuration
```
