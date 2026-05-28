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

bool imuReady = false;

void connectWiFi();
void setupImu();
void updateImu();
void readFlex(int flex[5]);
void postSample(int label, const int flex[5]);
String collectPayload(int label, const int flex[5]);
String endpoint(const char* path);

void setup() {
  Serial.begin(115200);
  delay(200);
  setupImu();
  connectWiFi();
  Serial.println("collect ready");
}

void loop() {
  updateImu();

  if (WiFi.status() != WL_CONNECTED) {
    connectWiFi();
  }

  if (!Serial.available()) {
    return;
  }

  char command = Serial.read();
  if (command < '0' || command > '5') {
    return;
  }

  int flex[5];
  int label = command - '0';
  readFlex(flex);
  postSample(label, flex);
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

void postSample(int label, const int flex[5]) {
  HTTPClient http;
  http.begin(endpoint("/api/collect"));
  http.addHeader("Content-Type", "application/json");
  int status = http.POST(collectPayload(label, flex));
  http.end();
  Serial.println(status);
}

String collectPayload(int label, const int flex[5]) {
  String payload = "{";
  payload += "\"label\":" + String(label) + ",";
  payload += "\"flex\":[";
  payload += String(flex[0]) + ",";
  payload += String(flex[1]) + ",";
  payload += String(flex[2]) + ",";
  payload += String(flex[3]) + ",";
  payload += String(flex[4]);
  payload += "]}";
  return payload;
}

String endpoint(const char* path) {
  return String(SERVER_BASE_URL) + String(path);
}
