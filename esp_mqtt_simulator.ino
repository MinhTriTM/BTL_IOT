/*
 * ESP32/ESP8266 MQTT Sensor Simulator
 * Giả lập dữ liệu nhiệt độ, độ ẩm theo chu kỳ sinh học của nấm
 * Gửi dữ liệu qua giao thức MQTT lên Broker (chạy trên Jetson Nano / PC)
 */

#if defined(ESP8266)
  #include <ESP8266WiFi.h>
#elif defined(ESP32)
  #include <WiFi.h>
#endif

#include <PubSubClient.h>

// ==================== CẤU HÌNH KẾT NỐI ====================
const char* ssid = "DThU STAFF";         // Tên WiFi của bạn
const char* password = "SSID_PASSWORD";   // Mật khẩu WiFi
const char* mqtt_server = "172.20.205.137"; // Địa chỉ IP của Jetson Nano (chạy MQTT Broker)
const int mqtt_port = 1883;

// Các Topic MQTT để gửi dữ liệu
const char* topic_temp = "mushroom/sensor/temperature";
const char* topic_hum = "mushroom/sensor/humidity";
const char* topic_soil = "mushroom/sensor/soil_moisture";
// ==========================================================

WiFiClient espClient;
PubSubClient client(espClient);
unsigned long lastMsg = 0;

void setup_wifi() {
  delay(10);
  Serial.println();
  Serial.print("Connecting to ");
  Serial.println(ssid);

  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  randomSeed(micros());

  Serial.println("");
  Serial.println("WiFi connected");
  Serial.print("IP address: ");
  Serial.println(WiFi.localIP());
}

void reconnect() {
  // Lặp lại cho đến khi kết nối được với MQTT Broker
  while (!client.connected()) {
    Serial.print("Attempting MQTT connection...");
    // Tạo Client ID ngẫu nhiên
    String clientId = "ESP-MushroomClient-";
    clientId += String(random(0xffff), HEX);
    
    if (client.connect(clientId.c_str())) {
      Serial.println("connected");
    } else {
      Serial.print("failed, rc=");
      Serial.print(client.state());
      Serial.println(" try again in 5 seconds");
      delay(5000);
    }
  }
}

void setup() {
  Serial.begin(115200);
  setup_wifi();
  client.setServer(mqtt_server, mqtt_port);
}

// Hàm giả lập tính toán giá trị nhiệt độ theo chu kỳ hình sin (ngày/đêm)
float simulate_temperature() {
  unsigned long now_ms = millis();
  // Giả lập 1 ngày trong thực tế trôi qua trong 5 phút (300000 ms) để test nhanh
  float angle = (2 * PI * now_ms) / 300000.0; 
  // Biến thiên nhiệt độ trung bình là 28 độ C, dao động +/- 4 độ C
  float base_temp = 28.0 + 4.0 * sin(angle);
  // Thêm một chút nhiễu nhỏ ngẫu nhiên +/- 0.2 độ C cho thực tế
  float noise = (random(-20, 20) / 100.0);
  return base_temp + noise;
}

// Hàm giả lập độ ẩm không khí (dao động ngược pha với nhiệt độ)
float simulate_humidity() {
  unsigned long now_ms = millis();
  float angle = (2 * PI * now_ms) / 300000.0; 
  // Độ ẩm trung bình 85%, dao động +/- 10%
  float base_hum = 85.0 - 10.0 * sin(angle);
  float noise = (random(-50, 50) / 100.0);
  float val = base_hum + noise;
  return constrain(val, 0.0, 100.0);
}

// Hàm giả lập độ ẩm phôi nấm (giảm dần theo thời gian, tăng đột ngột khi tưới)
float simulate_soil_moisture() {
  static float substrate_moisture = 80.0;
  // Cứ sau mỗi chu kỳ, độ ẩm phôi giảm nhẹ 0.1%
  substrate_moisture -= 0.1;
  
  // Giả lập chu kỳ phun sương tưới nước mỗi 2 phút (120000 ms), độ ẩm phôi hồi phục lên 85%
  if (millis() % 120000 < 5000) {
    substrate_moisture = 85.0;
  }
  
  float noise = (random(-10, 10) / 100.0);
  float val = substrate_moisture + noise;
  return constrain(val, 0.0, 100.0);
}

void loop() {
  if (!client.connected()) {
    reconnect();
  }
  client.loop();

  unsigned long now = millis();
  // Định kỳ gửi dữ liệu giả lập mỗi 10 giây (10000 ms) để theo dõi đồ thị realtime mượt mà
  if (now - lastMsg > 10000) {
    lastMsg = now;

    float temp = simulate_temperature();
    float hum = simulate_humidity();
    float soil = simulate_soil_moisture();

    // Chuyển đổi dữ liệu sang dạng chuỗi
    char temp_str[8];
    dtostrf(temp, 1, 2, temp_str);
    char hum_str[8];
    dtostrf(hum, 1, 2, hum_str);
    char soil_str[8];
    dtostrf(soil, 1, 2, soil_str);

    Serial.print("Publishing simulation data - Temp: ");
    Serial.print(temp_str);
    Serial.print("°C, Hum: ");
    Serial.print(hum_str);
    Serial.print("%, Soil: ");
    Serial.println(soil_str);

    // Gửi lên MQTT Broker
    client.publish(topic_temp, temp_str);
    client.publish(topic_hum, hum_str);
    client.publish(topic_soil, soil_str);
  }
}
