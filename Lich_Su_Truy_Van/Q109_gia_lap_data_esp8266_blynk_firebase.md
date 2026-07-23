# Q109: Giả lập dữ liệu ESP8266 CH340 đẩy Blynk, kéo về Firebase & Web Dashboard MushroomDiseaseDetection

## 1. Yêu cầu của người dùng
Thực hiện giả lập data bằng ESP8266 CH340 MCU đẩy data lên Blynk và để Firebase kéo về Dashboard. Ngoài ra nếu ESP không connect được WiFi thì có trang (Captive Portal) để người dùng chọn SSID và nhập Pass, nếu connect được thì đẩy data lên Blynk.
- Project ID: `mushroomdiseasedetection`
- Database URL: `https://mushroomdiseasedetection-default-rtdb.asia-southeast1.firebasedatabase.app`
- API Key: `AIzaSyAIrfFI1BfvXG7HkzQXYfwR5OJTqJkWpTo`
- Blynk Device: `NhaNam`, Template ID: `TMPL6cOlmYo30`, Auth Token: `M78ca7qlWcPAOCoOzknaJGaHJMlGWcfa`

## 2. Suy nghĩ (Thinking)
- Xây dựng firmware C++ hoàn chỉnh cho vi điều khiển ESP8266 CH340 (`esp8266_blynk_firebase.ino`).
- Tích hợp thư viện `WiFiManager` giúp tự động mở Access Point tên `Mushroom_IoT_Config` (IP `192.168.4.1`) với giao diện Captive Portal cho phép quét chọn Wi-Fi SSID và nhập Password trực tiếp từ điện thoại/máy tính khi không có Wi-Fi.
- Giả lập dữ liệu sinh học nhà nấm Vân Chi Đỏ (Nhiệt độ 22-28°C, Độ ẩm 80-90%RH, Cường độ ánh sáng 200-800lux, Nồng độ CO2 400-1000ppm).
- Gửi dữ liệu qua các Virtual Pins V0, V1, V2, V3, V4 của Blynk IoT Cloud.
- Đẩy trực tiếp dữ liệu đồng thời lên Firebase Realtime Database qua HTTPS REST Client.
- Viết script Python `blynk_firebase_bridge.py` để tự động kéo dữ liệu từ Blynk Cloud REST API về Firebase Realtime Database và SQLite local database.
- Thiết kế Web Dashboard HTML5/CSS3/JS (`index.html`) giao diện chuẩn Rich Modern Design System, kết nối Firebase SDK để hiển thị trực quan dữ liệu cảm biến Realtime, điều khiển 4 thiết bị Relay và theo dõi sơ đồ giàn nấm Vân Chi Đỏ.

## 3. Các tệp tin đã tạo
1. `esp8266_blynk_firebase.ino` - Firmware C++ cho ESP8266 CH340 + WiFiManager Captive Portal + Blynk + Firebase.
2. `blynk_firebase_bridge.py` - Script Python bridge đồng bộ Blynk API sang Firebase Realtime Database.
3. `index.html` - Web Dashboard giao diện Rich Aesthetics kết nối Firebase SDK.
4. `HUONG_DAN_ESP8266_BLYNK_FIREBASE.md` - Tài liệu hướng dẫn nạp code, đấu nối phần cứng và sử dụng Captive Portal.

## 4. Câu trả lời gửi người dùng
Đã hoàn thành toàn bộ mã nguồn firmware ESP8266, script cầu nối Python, tài liệu hướng dẫn đấu nối và Web Dashboard đầy đủ tính năng theo đúng các thông số Blynk và Firebase của dự án.
