/*
 * PROJECT: MushroomDiseaseDetection — Hệ Thống Giám Sát Nhà Nấm Vân Chi Đỏ
 * HARDWARE: ESP8266 NodeMCU CH340 (ESP-12E Module)
 * FUNCTION: Code giả lập dữ liệu cảm biến nông nghiệp nằm TRỰC TIẾP TRÊN ESP8266
 * FEATURE: Tích hợp ĐÈN LED_BUILTIN (Chân D0/GPIO16) NHẤP NHÁY BÁO TÍN HIỆU SỐNG!
 */

#define BLYNK_TEMPLATE_ID   "TMPL6cOlmYo30"
#define BLYNK_TEMPLATE_NAME "NhaNam"
#define BLYNK_AUTH_TOKEN    "CHANGE_ME_ROTATED_SECRET" // TODO: dat token moi trong secrets.h (khong commit), xem secrets.example.h

#include <ESP8266WiFi.h>
#include <DNSServer.h>
#include <ESP8266WebServer.h>
#include <WiFiManager.h>          // Thư viện Captive Portal chọn Wi-Fi tự động
#include <BlynkSimpleEsp8266.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClientSecure.h>

// Thông tin Firebase Realtime Database
const char* FIREBASE_HOST = "https://mushroomdiseasedetection-default-rtdb.asia-southeast1.firebasedatabase.app";
const char* FIREBASE_PATH = "/sensor_data.json";

// Khởi tạo timer định kỳ
BlynkTimer timer;

// Chân điều khiển Relay & LED Báo Tín Hiệu
#define RELAY1_PIN D1 // Quạt thông gió (GPIO 5)
#define RELAY2_PIN D2 // Máy phun sương (GPIO 4)
#define RELAY3_PIN D5 // Đèn quang hợp (GPIO 14)
#define RELAY4_PIN D6 // Còi báo sự cố (GPIO 12)
#define RESET_WIFI_PIN D7 // Nút bấm Reset Wi-Fi thủ công (GPIO 13)
#define LED_SIGNAL_PIN D0 // Đèn LED tích hợp dán sẵn trên mạch ESP8266 (GPIO 16)

// Biến lưu trữ thông số cảm biến giả lập
float sim_temp = 26.8;
float sim_hum = 87.5;
int   sim_co2 = 715;
int   sim_light = 640;
float sim_soil = 83.0;

// Hàm nhấp nháy LED_BUILTIN dán sẵn trên bo mạch ESP8266 để báo tín hiệu
void blinkSignalLED() {
  digitalWrite(LED_SIGNAL_PIN, LOW);  // Bật sáng LED (LED dán sẵn Active LOW)
  delay(150);                         // Sáng trong 150ms
  digitalWrite(LED_SIGNAL_PIN, HIGH); // Tắt LED
}

// Hàm giả lập biến thiên cảm biến thực tế trên ESP8266
void generateSimulatedSensorData() {
  sim_temp += (random(-5, 6) / 10.0);
  if (sim_temp < 24.5) sim_temp = 25.0;
  if (sim_temp > 31.0) sim_temp = 30.5;

  sim_hum += (random(-8, 9) / 10.0);
  if (sim_hum < 80.0) sim_hum = 82.0;
  if (sim_hum > 95.0) sim_hum = 92.0;

  sim_co2 += random(-15, 16);
  if (sim_co2 < 650) sim_co2 = 680;
  if (sim_co2 > 1200) sim_co2 = 1100;

  sim_light += random(-10, 11);
  if (sim_light < 500) sim_light = 550;
  if (sim_light > 800) sim_light = 750;

  sim_soil += (random(-3, 4) / 10.0);
  if (sim_soil < 75.0) sim_soil = 78.0;
  if (sim_soil > 90.0) sim_soil = 86.0;
}

// 🌐 Đẩy dữ liệu từ ESP8266 lên Firebase Realtime Database qua REST API
void sendDataToFirebase() {
  if (WiFi.status() == WL_CONNECTED) {
    WiFiClientSecure client;
    client.setInsecure(); // Bỏ qua kiểm tra SSL certificate để nạp mượt mạị
    HTTPClient http;

    String url = String(FIREBASE_HOST) + FIREBASE_PATH;
    http.begin(client, url);
    http.addHeader("Content-Type", "application/json");

    String jsonPayload = "{";
    jsonPayload += "\"temperature\":" + String(sim_temp, 1) + ",";
    jsonPayload += "\"humidity\":" + String(sim_hum, 1) + ",";
    jsonPayload += "\"co2\":" + String(sim_co2) + ",";
    jsonPayload += "\"light\":" + String(sim_light) + ",";
    jsonPayload += "\"soil_moisture\":" + String(sim_soil, 1) + ",";
    jsonPayload += "\"timestamp\":" + String(millis());
    jsonPayload += "}";

    int httpResponseCode = http.PUT(jsonPayload);
    if (httpResponseCode > 0) {
      Serial.print("✅ [ESP8266 ➔ Firebase Success]: ");
      Serial.println(httpResponseCode);
    } else {
      Serial.print("❌ [ESP8266 ➔ Firebase Error]: ");
      Serial.println(httpResponseCode);
    }
    http.end();
  }
}

// 📲 Đẩy dữ liệu từ ESP8266 lên Blynk Cloud IoT & Firebase (Chạy định kỳ mỗi 3 giây)
void sendSensorDataToCloud() {
  // 1. Nhấp nháy LED dán sẵn trên mạch ESP8266 báo tín hiệu đẩy data!
  blinkSignalLED();

  // 2. Tạo data giả lập mới trên ESP8266
  generateSimulatedSensorData();

  // 3. Đẩy dữ liệu lên Blynk Cloud qua Virtual Pins
  Blynk.virtualWrite(V0, sim_temp);  // V0: Nhiệt độ (°C)
  Blynk.virtualWrite(V1, sim_hum);   // V1: Độ ẩm (%RH)
  Blynk.virtualWrite(V2, sim_light); // V2: Cường độ sáng (lux)
  Blynk.virtualWrite(V3, sim_co2);   // V3: Nồng độ CO2 (ppm)
  Blynk.virtualWrite(V4, sim_soil);  // V4: Độ ẩm đất (%)

  Serial.println("==================================================");
  Serial.println("🚀 [ESP8266 SENSOR STREAM DATA PUSHED] 💡 LED BLINK!");
  Serial.print("🌡️ Temp: "); Serial.print(sim_temp); Serial.println(" °C");
  Serial.print("💧 Hum: "); Serial.print(sim_hum); Serial.println(" %RH");
  Serial.print("🌫️ CO2: "); Serial.print(sim_co2); Serial.println(" ppm");
  Serial.print("☀️ Light: "); Serial.print(sim_light); Serial.println(" lux");
  Serial.print("🌱 Soil: "); Serial.print(sim_soil); Serial.println(" %");

  // 4. Đẩy dữ liệu lên Firebase Realtime Database
  sendDataToFirebase();
}

// Các hàm nhận lệnh điều khiển Rơ-le từ ứng dụng Blynk
BLYNK_WRITE(V5) {
  int relayState = param.asInt();
  digitalWrite(RELAY1_PIN, relayState ? LOW : HIGH); // Module Relay Active LOW
  Serial.print("🌀 Blynk Toggle Relay 1 (Fan): "); Serial.println(relayState);
  blinkSignalLED();
}

BLYNK_WRITE(V6) {
  int relayState = param.asInt();
  digitalWrite(RELAY2_PIN, relayState ? LOW : HIGH);
  Serial.print("💦 Blynk Toggle Relay 2 (Fogger): "); Serial.println(relayState);
  blinkSignalLED();
}

BLYNK_WRITE(V7) {
  int relayState = param.asInt();
  digitalWrite(RELAY3_PIN, relayState ? LOW : HIGH);
  Serial.print("💡 Blynk Toggle Relay 3 (Light): "); Serial.println(relayState);
  blinkSignalLED();
}

BLYNK_WRITE(V8) {
  int relayState = param.asInt();
  digitalWrite(RELAY4_PIN, relayState ? LOW : HIGH);
  Serial.print("🔔 Blynk Toggle Relay 4 (Alarm): "); Serial.println(relayState);
  blinkSignalLED();
}

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println("\n🚀 KHỞI ĐỘNG ESP8266 MUSHROOM IOT GIẢ LẬP DATA PRO...");

  // Khởi tạo các chân Rơ-le & Đèn LED Báo Tín Hiệu
  pinMode(RELAY1_PIN, OUTPUT); digitalWrite(RELAY1_PIN, HIGH);
  pinMode(RELAY2_PIN, OUTPUT); digitalWrite(RELAY2_PIN, HIGH);
  pinMode(RELAY3_PIN, OUTPUT); digitalWrite(RELAY3_PIN, HIGH);
  pinMode(RELAY4_PIN, OUTPUT); digitalWrite(RELAY4_PIN, HIGH);
  pinMode(LED_SIGNAL_PIN, OUTPUT); digitalWrite(LED_SIGNAL_PIN, HIGH); // Mặc định tắt LED
  pinMode(RESET_WIFI_PIN, INPUT_PULLUP);

  // Chớp nháy LED 3 lần khi vừa bật nguồn để người dùng nhận biết mạch hoạt động!
  for (int i = 0; i < 3; i++) {
    digitalWrite(LED_SIGNAL_PIN, LOW); delay(100);
    digitalWrite(LED_SIGNAL_PIN, HIGH); delay(100);
  }

  // Khởi tạo WiFiManager kết nối Wi-Fi qua Captive Portal AP "Mushroom_IoT_Config"
  WiFiManager wifiManager;
  wifiManager.setMinimumSignalQuality(20);
  
  // Nút nhấn reset Wi-Fi thủ công (Bấm giữ D7 xuống GND)
  if (digitalRead(RESET_WIFI_PIN) == LOW) {
    Serial.println("🔄 Bấm nút D7: Xóa Wi-Fi cũ và phát Captive Portal Mushroom_IoT_Config!");
    wifiManager.resetSettings();
  }

  // Tự động mở Captive Portal "Mushroom_IoT_Config" (Mật khẩu CHANGE_ME_WIFI_PASSWORD) nếu đứt Wi-Fi
  if (!wifiManager.autoConnect("Mushroom_IoT_Config", "CHANGE_ME_WIFI_PASSWORD")) {
    Serial.println("❌ Kết nối Wi-Fi thất bại! Đang khởi động lại...");
    ESP.reset();
    delay(1000);
  }

  Serial.println("✅ Đã kết nối Wi-Fi thành công!");
  Serial.print("📡 Địa chỉ IP ESP8266: ");
  Serial.println(WiFi.localIP());

  // Khởi tạo Blynk Cloud
  Blynk.config(BLYNK_AUTH_TOKEN);
  
  // Cài đặt Timer gửi dữ liệu cảm biến định kỳ mỗi 3 giây (3000ms)
  timer.setInterval(3000L, sendSensorDataToCloud);
}

void loop() {
  Blynk.run();
  timer.run();
}
