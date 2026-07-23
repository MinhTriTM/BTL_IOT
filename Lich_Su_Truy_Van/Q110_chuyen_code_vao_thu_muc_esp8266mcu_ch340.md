# Q110: Chuyển toàn bộ mã nguồn vào thư mục ESP8266MCU_CH340

## 1. Yêu cầu của người dùng
Chuyển toàn bộ code vào thư mục `D:\IOT_NDNAM\ESP8266MCU_CH340`.

## 2. Suy nghĩ (Thinking)
- Đưa toàn bộ các tệp mã nguồn bao gồm Firmware Arduino (`ESP8266MCU_CH340.ino`), script Python Bridge (`blynk_firebase_bridge.py`), Web Dashboard (`index.html`) và Tài liệu hướng dẫn (`README.md`) vào đúng thư mục `D:\IOT_NDNAM\ESP8266MCU_CH340`.
- Đảm bảo tên file sketch trùng với tên thư mục `ESP8266MCU_CH340` (tức là `D:\IOT_NDNAM\ESP8266MCU_CH340\ESP8266MCU_CH340.ino`) để khi người dùng mở bằng Arduino IDE sẽ mở trực tiếp dự án mà không bị báo lỗi nạp/tự động tạo thư mục con.

## 3. Danh sách các file trong D:\IOT_NDNAM\ESP8266MCU_CH340\
1. `ESP8266MCU_CH340.ino`: Firmware chính Arduino C++ cho ESP8266 CH340 + WiFiManager Captive Portal + Blynk v2 + Firebase Realtime Database.
2. `blynk_firebase_bridge.py`: Script Python bridge kéo Blynk REST API về Firebase Realtime Database và SQLite local.
3. `index.html`: Web Dashboard giao diện Rich Aesthetics kết nối Firebase SDK.
4. `README.md`: Hướng dẫn nạp code và sử dụng Captive Portal Wi-Fi.

## 4. Kết quả
Đã đóng gói và cấu trúc thành công toàn bộ mã nguồn nằm gọn trong thư mục `D:\IOT_NDNAM\ESP8266MCU_CH340`.
