# DỰ ÁN GIẢ LẬP ESP8266 CH340 MCU — MUSHROOM DISEASE DETECTION

Thư mục dự án: `D:\IOT_NDNAM\ESP8266MCU_CH340\`

---

## 📂 Danh Sách Các File Trong Thư Mục

1. **`ESP8266MCU_CH340.ino`**: File mã nguồn chính Arduino C++ cho vi điều khiển ESP8266 CH340 tích hợp WiFiManager (Captive Portal), Blynk v2 IoT và Firebase Realtime Database.
2. **`blynk_firebase_bridge.py`**: Script Python chạy ngầm tự động pulling data từ Blynk REST API về Firebase Realtime Database và lưu trữ vào SQLite local database.
3. **`index.html`**: Web Dashboard giao diện Rich Modern Design System, kết nối Firebase SDK hiển thị trực quan các thông số Nhiệt độ, Độ ẩm, Cường độ Ánh sáng, $CO_2$, sơ đồ giàn nấm 5 tầng và điều khiển 4 thiết bị Relay.
4. **`README.md`**: File hướng dẫn chi tiết này.

---

## 🚀 Hướng Dẫn Nạp Và Sử Dụng

### 1. Nạp Firmware lên ESP8266 bằng Arduino IDE
- Cài đặt thư viện `WiFiManager` và `Blynk` trong Arduino IDE.
- Mở file `ESP8266MCU_CH340.ino` (Arduino IDE sẽ tự mở dự án thư mục `ESP8266MCU_CH340`).
- Chọn Board: **NodeMCU 1.0 (ESP-12E Module)** và cổng **COM (CH340)** tương ứng.
- Bấm **Upload**.

### 2. Sử dụng Wi-Fi Captive Portal
- Nếu ESP8266 không bắt được Wi-Fi, thiết bị phát mạng Wi-Fi AP tên `Mushroom_IoT_Config` (Pass: `CHANGE_ME_WIFI_PASSWORD`).
- Dùng điện thoại kết nối vào Wi-Fi này, trang chọn Wi-Fi sẽ tự động bật lên.
- Chọn SSID và nhập mật khẩu Wi-Fi của bạn để ESP8266 lưu và kết nối.
- Giữ nút ở chân **D7** 3 giây nếu muốn reset thông tin Wi-Fi cũ.

### 3. Mở Web Dashboard
- Mở trực tiếp file `index.html` bằng trình duyệt Web để theo dõi đồ thị và trạng thái hệ thống nhà nấm Realtime.
