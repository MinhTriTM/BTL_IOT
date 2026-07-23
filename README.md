# BTL_IOT — Hệ Thống IoT Giám Sát Nhà Nấm Vân Chi Đỏ

Dự án Báo Cáo Học Phần Internet of Things (IoT) ứng dụng vi điều khiển **ESP32-S3-DevKitC-1 (N8R2 Dual Type-C)** và **ESP8266 MCU-CH340**, kết hợp bộ 3 cảm biến chuẩn xác (DHT11, MQ-135, BH1750), 5 bóng LED trạng thái và hệ thống giám sát thời gian thực trên **Firebase Realtime Database & Mobile App (PWA)**.

---

## 🌟 Tính Năng Nổi Bật

- **Đo lường đa thông số môi trường**: Nhiệt độ (°C), Độ ẩm (%RH), Cường độ ánh sáng (Lux), Nồng độ khí CO2 / Chất lượng không khí (ppm).
- **Hệ thống 5 Đèn LED Cảnh Báo & Điều Khiển (Actuator Console)**:
  - **LED 1 (Xanh Dương - GPIO 15)**: Bật khi Độ ẩm < 80% (Cảnh báo phun sương).
  - **LED 2 (Đỏ - GPIO 16)**: Bật khi Nồng độ Gas/CO2 > 1000 ppm (Cảnh báo nguy hiểm).
  - **LED 3 (Trắng - GPIO 17)**: Bật khi Ánh sáng < 400 Lux (Chiếu sáng nhà nấm).
  - **LED 4 (Vàng - GPIO 18)**: Bật khi Nhiệt độ > 31°C (Cảnh báo quá nhiệt).
  - **LED 5 (Xanh Lá - GPIO 19)**: Bật khi Toàn bộ môi trường đạt ngưỡng An Toàn (Safe OK).
- **Chế độ Tự Động (Auto Mode) & Thủ Công (Manual Mode)**: Chuyển đổi linh hoạt từ ứng dụng di động và Web Dashboard.
- **Trạm Dự Phòng ESP8266 CH340**: Tự động phát Wi-Fi Captive Portal `Mushroom_IoT_Config` nếu ngắt kết nối.
- **Web Dashboard & Mobile Native App (PWA)**: Giao diện HSL hiện đại, hỗ trợ đồ thị lịch sử 24h và bảng điều khiển trực quan.

---

## 🔌 Sơ Đồ Đấu Nối Phần Cứng (ESP32-S3)

| Linh kiện | Chân linh kiện | Trở hạn dòng | Chân ESP32-S3 | Chức năng |
| :--- | :--- | :--- | :--- | :--- |
| **DHT11** | DATA | — | **GPIO 4** | Đọc Nhiệt độ & Độ ẩm |
| **MQ-135** | A0 (Analog) | — | **GPIO 5** | Đọc Nồng độ CO2 / Air Quality |
| **BH1750** | SDA / SCL | — | **GPIO 8 / 9** | Đọc Cường độ sáng (I2C Bus) |
| **LED 1 (Xanh dương)** | Chân dài (+) | 220Ω | **GPIO 15** | Cảnh báo độ ẩm |
| **LED 2 (Đỏ)** | Chân dài (+) | 220Ω | **GPIO 16** | Cảnh báo khí gas nguy hiểm |
| **LED 3 (Trắng)** | Chân dài (+) | 220Ω | **GPIO 17** | Chiếu sáng nhà nấm |
| **LED 4 (Vàng)** | Chân dài (+) | 220Ω | **GPIO 18** | Cảnh báo nhiệt độ |
| **LED 5 (Xanh lá)** | Chân dài (+) | 220Ω | **GPIO 19** | Trạng thái an toàn |
| **LED RGB Neopixel** | Tích hợp bo | — | **GPIO 48** | Nhấp nháy màu Xanh Ngọc khi stream data |

---

## 📁 Cấu Trúc Thư Mục Dự Án

```text
Báo Cáo Học Phần IOT/
├── BAO_CAO_DU_AN_MUSHROOM_IOT.docx   # Báo cáo chi tiết dạng Word đầy đủ mục lục
├── BAO_CAO_DU_AN_MUSHROOM_IOT.md     # Bản báo cáo chuẩn Markdown
├── index.html                         # Firebase Web Dashboard & Mobile App
├── esp32_s3_blynk_firebase.ino        # Code Firmware ESP32-S3 chính thức
├── esp8266_blynk_firebase.ino        # Code Firmware ESP8266 CH340 dự phòng
├── ESP8266MCU_CH340/                  # Thư mục dự án ESP8266 NodeMCU
└── README.md                          # Tài liệu hướng dẫn dự án
```

---

## 🚀 Hướng Dẫn Nạp Code & Triển Khai

1. Mở Arduino IDE -> Nạp firmware `esp32_s3_blynk_firebase.ino` vào ESP32-S3.
2. Nạp `ESP8266MCU_CH340.ino` vào ESP8266.
3. Mở `index.html` trên trình duyệt hoặc truy cập giao diện web để theo dõi thông số thời gian thực.
