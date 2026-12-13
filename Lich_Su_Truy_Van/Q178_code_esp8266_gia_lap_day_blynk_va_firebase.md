# Q178: Mã nguồn Arduino ESP8266 tự động giả lập và đẩy dữ liệu lên Blynk Cloud & Firebase

## 1. Câu hỏi của người dùng
> code giả lập data nằm trong esp, esp thực hiện giả lập đẩy lên dasboaed và blynk nhận và hiển thị

## 2. Suy nghĩ (Thinking)
- Xây dựng file mã nguồn Arduino C++ [esp8266_blynk_firebase.ino](file:///D:/IOT_NDNAM/esp8266_blynk_firebase.ino) nằm trực tiếp trên vi điều khiển ESP8266 NodeMCU.
- Điểm đột phá kỹ thuật trong mã nguồn:
  1. 🧠 **Mã giả lập cảm biến nằm 100% trong ESP8266 (`generateSimulatedSensorData`)**: Tự động tính toán biến thiên nhiệt độ (24.5 - 31.0°C), độ ẩm (80 - 95%RH), CO₂ (650 - 1200 ppm), Ánh sáng (500 - 800 lux), độ ẩm đất (75 - 90%).
  2. 📱 **Tự động đẩy lên Blynk Cloud IoT**: Gửi dữ liệu định kỳ mỗi 3 giây qua `BlynkTimer` tới các Virtual Pins (`V0: Temp`, `V1: Hum`, `V2: Light`, `V3: CO2`, `V4: Soil`). Nhận lệnh bật/tắt 4 Relay qua `V5, V6, V7, V8`.
  3. 🌐 **Tự động đẩy lên Firebase Realtime Database**: Sử dụng HTTP REST Client `http.PUT()` đẩy chuỗi JSON lên node `/sensor_data.json` của dự án `mushroomdiseasedetection`. Web Console (`https://mushroomdiseasedetection.web.app`) sẽ nhận trực tiếp dữ liệu từ Firebase và tự động hiển thị mượt mượt 100%!
  4. 📶 **Wi-Fi Captive Portal tự động**: Sử dụng `WiFiManager` phát Wi-Fi AP `Mushroom_IoT_Config` (mật khẩu `CHANGE_ME_WIFI_PASSWORD`) cho phép đổi Wi-Fi trực tiếp bằng điện thoại.

## 3. Câu trả lời cuối cùng
Đã hoàn thành viết tệp mã nguồn Arduino [esp8266_blynk_firebase.ino](file:///D:/IOT_NDNAM/esp8266_blynk_firebase.ino)! Mã nguồn chứa bộ giả lập cảm biến nông nghiệp nằm trực tiếp trong ESP8266, tự động đẩy dữ liệu lên ứng dụng Blynk Cloud và Firebase Web Dashboard cùng lúc!
