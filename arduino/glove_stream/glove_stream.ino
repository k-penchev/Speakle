#include <Arduino.h>
#include <HTTPClient.h>
#include <WiFi.h>
#include <Wire.h>

#if __has_include("config.h")
#include "config.h"
#else
#include "config.example.h"
#endif

const int THUMB_PIN = 39;
const int INDEX_PIN = 34;
const int MIDDLE_PIN = 35;
const int RING_PIN = 32;
const int PINKY_PIN = 33;
const unsigned long STREAM_INTERVAL_MS = 250;

unsigned long lastStreamAt = 0;
bool imuReady = false;

void connectWiFi();
void setupImu();
void updateImu();
void readFlex(int flex[5]);
void postFlex(const int flex[5]);
String livePayload(const int flex[5]);
String endpoint(const char* path);

void setup() {
  Serial.begin(115200);
  delay(200);
  setupImu();
  connectWiFi();
  Serial.println("stream ready");
}

void loop() {
  updateImu();

  if (WiFi.status() != WL_CONNECTED) {
    connectWiFi();
  }

  unsigned long now = millis();
  if (now - lastStreamAt < STREAM_INTERVAL_MS) {
    return;
  }

  lastStreamAt = now;
  int flex[5];
  readFlex(flex);
  postFlex(flex);
}

void connectWiFi() {
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  Serial.print("wifi");

  while (WiFi.status() != WL_CONNECTED) {
    delay(400);
    Serial.print(".");
  }

  Serial.println(" connected");
}

void setupImu() {
  Wire.begin();
  imuReady = true;
}

void updateImu() {
  if (!imuReady) {
    return;
  }
}

void readFlex(int flex[5]) {
  flex[0] = analogRead(THUMB_PIN);
  flex[1] = analogRead(INDEX_PIN);
  flex[2] = analogRead(MIDDLE_PIN);
  flex[3] = analogRead(RING_PIN);
  flex[4] = analogRead(PINKY_PIN);
}

void postFlex(const int flex[5]) {
  HTTPClient http;
  http.begin(endpoint("/api/data"));
  http.addHeader("Content-Type", "application/json");
  int status = http.POST(livePayload(flex));
  http.end();
  Serial.println(status);
}

String livePayload(const int flex[5]) {
  String payload = "{";
  payload += "\"thumb\":" + String(flex[0]) + ",";
  payload += "\"index\":" + String(flex[1]) + ",";
  payload += "\"middle\":" + String(flex[2]) + ",";
  payload += "\"ring\":" + String(flex[3]) + ",";
  payload += "\"pinky\":" + String(flex[4]);
  payload += "}";
  return payload;
}

String endpoint(const char* path) {
  return String(SERVER_BASE_URL) + String(path);
}
