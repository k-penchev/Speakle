# Phase 5: ESP32 Firmware

## Goal

Replace the monolithic sketch with organized ESP32 streaming and collection firmware.

## Scope

- Create live streaming sketch
- Create collection sketch
- Add config examples
- Use local `config.h` for private values
- Preserve flex order
- Keep IMU scaffolding
- Send flex-only prediction payloads
- Keep serial output concise

## Out of Scope

- Python model changes
- Frontend changes
- Dataset relabeling
- IMU prediction input

## Owned Files

```text
arduino/glove_stream/glove_stream.ino
arduino/glove_stream/config.example.h
arduino/glove_stream/config.h
arduino/collect/collect.ino
arduino/collect/config.example.h
arduino/collect/config.h
```

## Config Contract

Example config:

```cpp
const char* WIFI_SSID = "your-ssid";
const char* WIFI_PASSWORD = "your-password";
const char* SERVER_BASE_URL = "http://192.168.1.100:5000";
```

Private values must live only in local `config.h`.

## Streaming Behavior

- Connect to WiFi
- Read flex sensors in order
- Update IMU internally when available
- POST to `/api/data`
- Send `thumb`, `index`, `middle`, `ring`, `pinky`
- Do not send IMU values
- Use a stable interval

## Collection Behavior

- Connect to WiFi
- Accept serial commands `0` through `5`
- Capture one sample per command
- POST to `/api/collect`
- Send label and flex array
- Use label `5` for `REST`

## Validation

Confirm:

- Sketches compile for ESP32
- Config examples contain placeholders only
- Private configs are not committed
- Stream sketch posts valid live JSON
- Collection sketch posts valid labeled JSON
- Flex order matches dataset order
- IMU values are not sent to the server

## Commit

Recommended commits:

```text
feat: add esp32 streaming firmware
feat: add esp32 collection firmware
refactor: isolate firmware configuration
```

## Exit Criteria

- ESP32 can stream flex readings to Flask
- ESP32 can collect labeled samples
- Firmware is organized and credentials are isolated
