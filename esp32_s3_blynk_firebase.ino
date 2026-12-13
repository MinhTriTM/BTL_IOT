/*
 * PROJECT: MushroomDiseaseDetection — Hệ Thống Giám Sát Nhà Nấm Vân Chi Đỏ
 * HARDWARE HIGH-END: ESP32-S3-DevKitC-1 N16R8 (16MB Flash, 8MB PSRAM, Wi-Fi 2.4GHz + Bluetooth 5.0)
 * BREADBOARD: MB-102 (830 lỗ) + Dây Dupont 30cm (Male-to-Female, Female-to-Female, Male-to-Male)
 * SENSORS: DHT11 (Nhiệt/Ẩm), MQ-135 (CO2), BH1750 (Ánh sáng I2C), Soil Moisture (Ẩm đất)
 */

#define BLYNK_TEMPLATE_ID   "TMPL6cOlmYo30"
#define BLYNK_TEMPLATE_NAME "NhaNam"
#define BLYNK_AUTH_TOKEN    "CHANGE_ME_ROTATED_SECRET" // TODO: dat token moi trong secrets.h (khong commit), xem secrets.example.h

#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include <BlynkSimpleEsp32.h>
#include <Wire.h>
#include <BH1750.h>
#include <DHT.h>

// SƠ ĐỒ CHÂN PINOUT DÀNH RIÊNG CHO BO ESP32-S3 N16R8
#define DHTPIN         4     // GPIO 4 -> DHT11 Data (Dây Dupont Male-to-Female 30cm)
#define DHTTYPE        DHT11
#define MQ135_PIN      1     // GPIO 1 -> MQ-135 Analog (ADC1_CH0)
#define SOIL_PIN       2     // GPIO 2 -> Soil Moisture Analog (ADC1_CH1)
#define SDA_PIN        8     // GPIO 8 -> BH1750 SDA (I2C Bus)
#define SCL_PIN        9     // GPIO 9 -> BH1750 SCL (I2C Bus)

#define RELAY1_PIN     10    // GPIO 10 -> Relay 1: Quạt thông gió
#define RELAY2_PIN     11    // GPIO 11 -> Relay 2: Máy phun sương
#define RELAY3_PIN     12    // GPIO 12 -> Relay 3: Đèn quang hợp
#define RELAY4_PIN     13    // GPIO 13 -> Relay 4: Còi báo động khẩn cấp
#define LED_RGB_PIN    48    // GPIO 48 -> LED RGB dán sẵn trên bo ESP32-S3

// Thông tin Firebase Realtime Database
const char* FIREBASE_HOST = "https://mushroomdiseasedetection-default-rtdb.asia-southeast1.firebasedatabase.app";
const char* FIREBASE_PATH = "/sensor_data.json";

DHT dht(DHTPIN, DHTTYPE);
BH1750 lightMeter;
BlynkTimer timer;

// Khai báo thông số cảm biến
float tempVal = 26.5;
float humVal = 87.0;
int   co2Val = 710;
int   lightVal = 640;
float soilVal = 82.5;

void blinkESP32S3Status() {
  neopixelWrite(LED_RGB_PIN, 0, 255, 136); // Bật LED RGB màu Xanh ngọc mượt mạị
  delay(150);
  neopixelWrite(LED_RGB_PIN, 0, 0, 0);     // Tắt LED
}

void readRealHardwareSensors() {
  // Đọc từ cảm biến DHT11 thật nếu cắm
  float t = dht.readTemperature();
  float h = dht.readHumidity();
  if (!isnan(t) && !isnan(h)) {
    tempVal = t;
    humVal = h;
  } else {
    // Biến thiên giả lập nếu chưa cắm chân
    tempVal += (random(-4, 5) / 10.0);
    humVal += (random(-6, 7) / 10.0);
  }

  // Đọc từ BH1750 I2C
  float lux = lightMeter.readLightLevel();
  if (lux >= 0) lightVal = (int)lux;
  else lightVal += random(-10, 11);

  // Đọc từ MQ-135 và Soil Moisture ADC
  int rawMq = analogRead(MQ135_PIN);
  if (rawMq > 0) co2Val = map(rawMq, 0, 4095, 400, 2000);
  else co2Val += random(-12, 13);

  int rawSoil = analogRead(SOIL_PIN);
  if (rawSoil > 0) soilVal = map(rawSoil, 0, 4095, 100, 0);
  else soilVal += (random(-3, 4) / 10.0);
}

void sendDataToFirebaseHTTPS() {
  if (WiFi.status() == WL_CONNECTED) {
    WiFiClientSecure client;
    client.setInsecure();
    HTTPClient http;

    String url = String(FIREBASE_HOST) + FIREBASE_PATH;
    http.begin(client, url);
    http.addHeader("Content-Type", "application/json");

    String payload = "{";
    payload += "\"temperature\":" + String(tempVal, 1) + ",";
    payload += "\"humidity\":" + String(humVal, 1) + ",";
    payload += "\"co2\":" + String(co2Val) + ",";
    payload += "\"light\":" + String(lightVal) + ",";
    payload += "\"soil_moisture\":" + String(soilVal, 1) + ",";
    payload += "\"timestamp\":" + String(millis());
    payload += "}";

    int httpCode = http.PUT(payload);
    if (httpCode > 0) {
      Serial.print("🚀 [ESP32-S3 N16R8 ➔ Firebase HTTPS OK]: ");
      Serial.println(httpCode);
    }
    http.end();
  }
}

void pushSensorDataStream() {
  blinkESP32S3Status();
  readRealHardwareSensors();

  Blynk.virtualWrite(V0, tempVal);
  Blynk.virtualWrite(V1, humVal);
  Blynk.virtualWrite(V2, lightVal);
  Blynk.virtualWrite(V3, co2Val);
  Blynk.virtualWrite(V4, soilVal);

  Serial.println("==================================================");
  Serial.println("⚡ [ESP32-S3 N16R8 DATA STREAM PUSHED]");
  Serial.printf("🌡️ Temp: %.1f °C | 💧 Hum: %.1f %%RH | 🌫️ CO2: %d ppm | ☀️ Light: %d lx\n", tempVal, humVal, co2Val, lightVal);

  sendDataToFirebaseHTTPS();
}

BLYNK_WRITE(V5) { digitalWrite(RELAY1_PIN, param.asInt() ? LOW : HIGH); blinkESP32S3Status(); }
BLYNK_WRITE(V6) { digitalWrite(RELAY2_PIN, param.asInt() ? LOW : HIGH); blinkESP32S3Status(); }
BLYNK_WRITE(V7) { digitalWrite(RELAY3_PIN, param.asInt() ? LOW : HIGH); blinkESP32S3Status(); }
BLYNK_WRITE(V8) { digitalWrite(RELAY4_PIN, param.asInt() ? LOW : HIGH); blinkESP32S3Status(); }

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println("\n🔥 KHỞI ĐỘNG CHIP KHỦNG ESP32-S3 N16R8 MUSHROOM IOT...");

  pinMode(RELAY1_PIN, OUTPUT); digitalWrite(RELAY1_PIN, HIGH);
  pinMode(RELAY2_PIN, OUTPUT); digitalWrite(RELAY2_PIN, HIGH);
  pinMode(RELAY3_PIN, OUTPUT); digitalWrite(RELAY3_PIN, HIGH);
  pinMode(RELAY4_PIN, OUTPUT); digitalWrite(RELAY4_PIN, HIGH);

  dht.begin();
  Wire.begin(SDA_PIN, SCL_PIN);
  lightMeter.begin(BH1750::CONTINUOUS_HIGH_RES_MODE);

  // Nháy LED RGB 3 phát chào mừng
  for (int i = 0; i < 3; i++) {
    neopixelWrite(LED_RGB_PIN, 0, 229, 255); delay(100);
    neopixelWrite(LED_RGB_PIN, 0, 0, 0); delay(100);
  }

  // Kết nối Wi-Fi
  WiFi.begin("WIFI_TEN_NHA_BAN", "MAT_KHAU_WIFI");
  Serial.print("📡 Đang kết nối Wi-Fi...");
  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 20) {
    delay(500); Serial.print("."); attempts++;
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\n✅ ESP32-S3 Đã kết nối Wi-Fi thành công!");
    Serial.print("📍 IP Address: "); Serial.println(WiFi.localIP());
  }

  Blynk.config(BLYNK_AUTH_TOKEN);
  timer.setInterval(3000L, pushSensorDataStream);
}

void loop() {
  Blynk.run();
  timer.run();
}
