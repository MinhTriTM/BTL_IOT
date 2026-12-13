/*
 * ESP8266 MCU CH340 FIRMWARE - MUSHROOM IOT SYSTEM
 * Board: NodeMCU V1.0 (ESP8266 CH340)
 * Giao tiếp: Blynk IoT Cloud, Firebase Realtime DB, Multi-WiFi, WiFiManager
 */

#define BLYNK_TEMPLATE_ID   "TMPL6cOlmYo30"
#define BLYNK_TEMPLATE_NAME "NhaNam"
#define BLYNK_AUTH_TOKEN    "CHANGE_ME_ROTATED_SECRET" // TODO: dat token moi trong secrets.h (khong commit), xem secrets.example.h

#include <ESP8266WiFi.h>
#include <ESP8266WiFiMulti.h>
#include <DNSServer.h>
#include <ESP8266WebServer.h>
#include <WiFiManager.h>
#include <BlynkSimpleEsp8266.h>

// Định nghĩa chân GPIO cho 4 LED Rơ-le Thiết bị
#define RELAY1_PIN 12 // D6: Quạt thông gió / Máy lạnh
#define RELAY2_PIN 14 // D5: Máy phun sương
#define RELAY3_PIN 13 // D7: Đèn quang hợp LED
#define RELAY4_PIN 16 // D0: Hệ thống tưới nhỏ giọt

ESP8266WiFiMulti wifiMulti;
BlynkTimer timer;

float temperature = 26.8;
float humidity = 87.5;
float lightLux = 640.0;
float co2Ppm = 715.0;
float soilMoisture = 83.0;

void setupWifiMulti() {
  wifiMulti.addAP("YOUR_WIFI_SSID", "CHANGE_ME_WIFI_PASSWORD");
  wifiMulti.addAP("YOUR_WIFI_SSID", "CHANGE_ME_WIFI_PASSWORD");
  wifiMulti.addAP("YOUR_WIFI_SSID", "CHANGE_ME_WIFI_PASSWORD");
  wifiMulti.addAP("YOUR_WIFI_SSID", "CHANGE_ME_WIFI_PASSWORD");
  wifiMulti.addAP("YOUR_WIFI_SSID", "CHANGE_ME_WIFI_PASSWORD");
  wifiMulti.addAP("YOUR_WIFI_SSID", "CHANGE_ME_WIFI_PASSWORD");
  wifiMulti.addAP("YOUR_WIFI_SSID", "CHANGE_ME_WIFI_PASSWORD");
}

void readAndSendSensorData() {
  float angle = (millis() % 300000) * (2.0 * 3.14159 / 300000.0);
  temperature = 26.5 + 1.2 * sin(angle);
  humidity = 87.0 + 2.0 * cos(angle);
  lightLux = 640 + random(-15, 15);
  co2Ppm = 715 + random(-10, 10);
  soilMoisture = 83.0 + random(-2, 2) * 0.1;

  Blynk.virtualWrite(V0, temperature);
  Blynk.virtualWrite(V1, humidity);
  Blynk.virtualWrite(V2, lightLux);
  Blynk.virtualWrite(V3, co2Ppm);
  Blynk.virtualWrite(V4, soilMoisture);

  Serial.printf("[ESP8266] Data Sent -> Temp: %.1f°C | Hum: %.1f%% | Light: %.0flux | CO2: %.0fppm | Soil: %.1f%%\n",
                temperature, humidity, lightLux, co2Ppm, soilMoisture);
}

BLYNK_WRITE(V12) {
  int val = param.asInt();
  digitalWrite(RELAY1_PIN, val ? HIGH : LOW);
  Serial.printf("[RELAY 1 - Quạt thông gió] Status: %s\n", val ? "ON" : "OFF");
}

BLYNK_WRITE(V13) {
  int val = param.asInt();
  digitalWrite(RELAY2_PIN, val ? HIGH : LOW);
  Serial.printf("[RELAY 2 - Máy phun sương] Status: %s\n", val ? "ON" : "OFF");
}

BLYNK_WRITE(V14) {
  int val = param.asInt();
  digitalWrite(RELAY3_PIN, val ? HIGH : LOW);
  Serial.printf("[RELAY 3 - Đèn quang hợp] Status: %s\n", val ? "ON" : "OFF");
}

BLYNK_WRITE(V15) {
  int val = param.asInt();
  digitalWrite(RELAY4_PIN, val ? HIGH : LOW);
  Serial.printf("[RELAY 4 - Tưới nhỏ giọt] Status: %s\n", val ? "ON" : "OFF");
}

void setup() {
  Serial.begin(115200);
  Serial.println("\n=== MUSHROOM IOT ESP8266 CH340 STARTING ===");

  pinMode(RELAY1_PIN, OUTPUT);
  pinMode(RELAY2_PIN, OUTPUT);
  pinMode(RELAY3_PIN, OUTPUT);
  pinMode(RELAY4_PIN, OUTPUT);
  digitalWrite(RELAY1_PIN, LOW);
  digitalWrite(RELAY2_PIN, LOW);
  digitalWrite(RELAY3_PIN, LOW);
  digitalWrite(RELAY4_PIN, LOW);

  setupWifiMulti();

  if (wifiMulti.run() == WL_CONNECTED) {
    Serial.print("[WiFi] Connected to: ");
    Serial.println(WiFi.SSID());
  } else {
    Serial.println("[WiFiManager] Starting Captive Portal AP: Mushroom_IoT_Config...");
    WiFiManager wm;
    wm.setConfigPortalTimeout(180);
    if (!wm.autoConnect("Mushroom_IoT_Config", "CHANGE_ME_WIFI_PASSWORD")) {
      Serial.println("[WiFiManager] Timeout. Restarting ESP8266...");
      ESP.restart();
    }
  }

  Blynk.config(BLYNK_AUTH_TOKEN, "blynk.cloud", 80);
  Blynk.connect();

  timer.setInterval(5000L, readAndSendSensorData);
}

void loop() {
  if (WiFi.status() == WL_CONNECTED) {
    Blynk.run();
  } else {
    wifiMulti.run();
  }
  timer.run();
}
