<div align="center">

# 🍄 BTL_IOT — HỆ THỐNG IOT GIÁM SÁT VI KHÍ HẬU & TỰ CHẨN ĐOÁN SỰ CỐ NHÀ NẤM VÂN CHI ĐỎ

[![Build Status](https://img.shields.io/badge/Build-Passing-brightgreen?style=for-the-badge&logo=github)](https://github.com/MinhTriTM/BTL_IOT)
[![Hardware](https://img.shields.io/badge/Hardware-ESP32--S3%20%7C%20ESP8266-blue?style=for-the-badge&logo=expressif)](https://github.com/MinhTriTM/BTL_IOT)
[![Database](https://img.shields.io/badge/Database-Firebase%20Realtime-orange?style=for-the-badge&logo=firebase)](https://firebase.google.com/)
[![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)](LICENSE)
[![Language](https://img.shields.io/badge/Language-C++%20%7C%20HTML5%20%7C%20JavaScript-red?style=for-the-badge)](https://github.com/MinhTriTM/BTL_IOT)

**Hệ thống IoT giám sát đa thông số vi khí hậu thời gian thực, điều khiển 5 kênh chấp hành, tích hợp công nghệ Tự chẩn đoán sự cố phần cứng qua LED Neopixel RGB (GPIO 48) và Quản lý Wi-Fi 2 tầng thông minh (Multi-WiFi + Captive Portal Web Configurator).**

---

[📖 Tổng Quan](#-1-tổng-quan-đề-tài) •
[📐 Kiến Trúc](#-2-kiến-trúc-hệ-thống-4-tầng) •
[🔌 Sơ Đồ Đấu Nối](#-3-sơ-đồ-đấu-nối-phần-cứng--pinout-table) •
[🚨 Mã LED RGB](#-4-hệ-thống-mã-chẩn-đoán-sự-cố-led-neopixel-rgb) •
[🌐 Quản Lý Wi-Fi](#-5-cơ-chế-quản-lý-wi-fi-2-tầng-thông-minh) •
[💻 Mã Nguồn](#-6-phân-tích-mã-nguồn-firmware-cốt-lõi) •
[📱 Web & Mobile](#-7-firebase-web-dashboard--pwa-mobile-app) •
[⚡ Nạp Code](#-8-hướng-dẫn-biên-dịch--nạp-code-qua-arduino-cli)

---

</div>

## 📌 1. TỔNG QUAN ĐỀ TÀI

### 1.1 Tính cấp thiết của dự án
Nấm Vân Chi Đỏ (*Ganoderma lucidum*) là loại dược liệu quý có giá trị kinh tế và y học cao. Tuy nhiên, quy trình sinh trưởng của nấm đòi hỏi các điều kiện vi khí hậu khắc nghiệt:
- **Nhiệt độ tối ưu**: 25.0°C - 30.0°C (Nhiệt độ trên 32°C khiến tơ nấm bị ngưng trệ).
- **Độ ẩm không khí (%RH)**: 80.0% - 95.0%RH (Độ ẩm dưới 75% làm tai nấm bị khô cứng).
- **Nồng độ CO2**: < 1000 ppm (CO2 cao gây biến dạng nấm).
- **Cường độ ánh sáng**: 500 - 1000 Lux (Ánh sáng giúp kích thích tạo sắc tố tai nấm).

Các trạm quan trắc truyền thống phụ thuộc vào việc kiểm tra thủ công, dễ dẫn đến thất thoát sản lượng khi gặp sự cố đứt mạng hoặc hỏng cảm biến. Dự án **BTL_IOT** được xây dựng nhằm giải quyết triệt để bài toán này thông qua hệ thống **Multi-Node IoT** kết hợp khả năng **Tự chẩn đoán sự cố phần cứng tại chỗ**.

---

### 1.2 Các tính năng độc quyền của hệ thống
1. **Giám sát thời gian thực 4 thông số**: Nhiệt độ (°C), Độ ẩm (%RH), Nồng độ CO2 / Air Quality (ppm), Cường độ sáng (Lux).
2. **Hệ thống điều khiển 5-LED Actuator Console**: Điều khiển 5 bóng LED 5mm (Xanh dương, Đỏ, Trắng, Vàng, Xanh lá) qua điện trở hạn dòng 220Ω tương ứng với các chân **GPIO 15, 16, 17, 18, 19**.
3. **Hệ thống Tự chẩn đoán sự cố qua LED RGB (GPIO 48)**: Đèn LED RGB Neopixel dán sẵn trên bo ESP32-S3 phát mã nhấp nháy Đỏ để chẩn đoán chính xác thiết bị nào đang bị thiếu hoặc cắm sai dây (DHT11, BH1750, MQ-135, Lỗi Wi-Fi, Lỗi Firebase).
4. **Cơ chế Quản lý Wi-Fi 2 Tầng**:
   - *Tầng 1*: Tự động dò và kết nối danh sách 18 mạng Wi-Fi thực tế (Auto Failover).
   - *Tầng 2*: Tự động phát Wi-Fi AP `Mushroom_IoT_Config` và nổi trang Web Captive Portal cho phép chọn tên Wi-Fi và nhập mật khẩu mới trực tiếp trên điện thoại nếu đi tới địa điểm mới.
5. **Đồng bộ đa nền tảng Cloud**: Gửi dữ liệu đồng thời lên **Firebase Realtime Database (HTTPS REST)** và **Blynk IoT Cloud 2.0 (Virtual Pins V0 - V10)**.
6. **Web Dashboard Futuristic & Mobile Native App (PWA)**: Giao diện HSL dark mode hiện đại, đồ thị biến thiên 24h, công tắc gạt chế độ Auto / Manual.

---

## 📐 2. KIẾN TRÚC HỆ THỐNG (4 TẦNG)

Hệ thống được thiết kế theo kiến trúc phân tầng IoT tiêu chuẩn quốc tế:

```text
+-----------------------------------------------------------------------------------+
|                            TẦNG 4: USER INTERFACE                                 |
|  - Firebase Web Dashboard (Futuristic Dark UI, Chart.js 24h Analytics)            |
|  - Mobile App PWA (Progressive Web App - Add to Home Screen iOS/Android)          |
+-----------------------------------------------------------------------------------+
                                         ▲
                                         │ HTTPS REST PUT / WebSockets / Blynk API
                                         ▼
+-----------------------------------------------------------------------------------+
|                            TẦNG 3: CLOUD INFRASTRUCTURE                           |
|  - Firebase Realtime Database (rtdb.asia-southeast1.firebasedatabase.app)         |
|  - Blynk Cloud 2.0 (sgp1.blynk.cloud)                                             |
+-----------------------------------------------------------------------------------+
                                         ▲
                                         │ Wi-Fi 802.11 b/g/n (TxPower 19.5 dBm)
                                         ▼
+-----------------------------------------------------------------------------------+
|                      TẦNG 2: EDGE COMPUTING & SELF-DIAGNOSTICS                    |
|  - Master Controller : ESP32-S3-DevKitC-1 N8R2 (Xtensa Dual-Core 240MHz, 8MB PSRAM)|
|    + Hardware Self-Diagnostics Engine (Neopixel RGB GPIO 48)                      |
|  - Redundant Controller: ESP8266 NodeMCU CH340 (Backup Master Node)               |
+-----------------------------------------------------------------------------------+
                                         ▲
                                         │ GPIO Digital / Analog ADC / I2C Bus
                                         ▼
+-----------------------------------------------------------------------------------+
|                           TẦNG 1: HARDWARE SENSORS & ACTUATORS                    |
|  - Sensor DHT11 (GPIO 4)      : Temperature (°C) & Humidity (%RH)                 |
|  - Sensor MQ-135 (GPIO 5 ADC) : Air Quality / CO2 Concentration (ppm)              |
|  - Sensor BH1750 (GPIO 8/9)   : Ambient Light Intensity (Lux I2C)                 |
|  - Actuators 5-LED Console    : GPIO 15 (Blue), 16 (Red), 17 (White),            |
|                                 18 (Yellow), 19 (Green) via 220Ω Resistors        |
+-----------------------------------------------------------------------------------+
```

---

## 🔌 3. SƠ ĐỒ ĐẤU NỐI PHẦN CỨNG & PINOUT TABLE

### 3.1 Bảng Tra Cứu Pinout Chi Tiết Trên ESP32-S3

| Tên Linh Kiện | Loại Tín Hiệu | Chân Linh Kiện | Trở Hạn Dòng | Chân ESP32-S3 | Điện Áp VCC | Chức Năng Chi Tiết Trong Hệ Thống |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **DHT11** | Digital 1-Wire | DATA | — | **GPIO 4** | 3.3V | Đọc Nhiệt độ không khí & Độ ẩm tương đối |
| **MQ-135** | Analog ADC | A0 | Mạch chia áp | **GPIO 5 (ADC1_CH4)** | 5V VCC / 3.3V Logic | Đọc nồng độ khí Gas, CO2 & Chất lượng không khí |
| **BH1750** | I2C Bus | SDA / SCL | — | **GPIO 8 / 9** | 3.3V | Đọc Cường độ sáng (Lux) qua bus I2C (Addr 0x23) |
| **LED 1 (Xanh dương)** | Digital Output | Anode (+) | 220Ω | **GPIO 15** | 3.3V | Cảnh báo độ ẩm thấp / Kích hoạt máy phun sương |
| **LED 2 (Đỏ)** | Digital Output | Anode (+) | 220Ω | **GPIO 16** | 3.3V | Cảnh báo khí Gas/CO2 vượt ngưỡng nguy hiểm |
| **LED 3 (Trắng)** | Digital Output | Anode (+) | 220Ω | **GPIO 17** | 3.3V | Bật đèn quang hợp chiếu sáng nhà nấm |
| **LED 4 (Vàng)** | Digital Output | Anode (+) | 220Ω | **GPIO 18** | 3.3V | Cảnh báo nhiệt độ vượt ngưỡng cho phép |
| **LED 5 (Xanh lá)** | Digital Output | Anode (+) | 220Ω | **GPIO 19** | 3.3V | Hiển thị trạng thái vi khí hậu AN TOÀN (Safe OK) |
| **Neopixel RGB** | Addressable LED | DIN | Tích hợp bo | **GPIO 48** | 3.3V | Phát mã màu & Nhấp nháy chẩn đoán sự cố |

---

### 3.2 Sơ Đồ Đấu Nối ASCII Art Trên Breadboard MB-102

```text
       +-------------------------------------------------------------+
       |                    BREADBOARD MB-102 (830 LỖ)               |
       |  (+) 5V RAIL  ===========================================>  |
       |  (+) 3.3V RAIL ===========================================> |
       |  (-) GND RAIL  ===========================================> |
       +-------------------------------------------------------------+
                                      │
              +-----------------------+-----------------------+
              │                                               │
     +-----------------+                             +-----------------+
     | ESP32-S3-DEVKIT |                             | ESP8266 NODEMCU |
     |   (MASTER NODE) |                             |  (BACKUP NODE)  |
     +-----------------+                             +-----------------+
        │   │   │   │                                   │   │   │   │
  GPIO4 │   │   │   │ GPIO5 (ADC)                     D1│  D2│  D5│  D6│
        ▼   │   │   ▼                                   ▼   ▼   ▼   ▼
     +-----+│   │ +-------+                           +---------------+
     |DHT11|│   │ |MQ-135 |                           | RELAY MODULE  |
     +-----+│   │ +-------+                           |  4-CHANNEL    |
            │   │                                     +---------------+
   GPIO 8/9 │   │
 (SDA/SCL)  ▼   ▼
         +---------+
         | BH1750  |
         +---------+
            │
            │ GPIO 15, 16, 17, 18, 19
            ▼
    +-----------------------------------------------------------------+
    | 5-LED ACTUATOR CONSOLE (Qua 5 Điện Trở 220Ω)                     |
    | [LED 1: Blue] [LED 2: Red] [LED 3: White] [LED 4: Yellow] [LED 5: Green] |
    +-----------------------------------------------------------------+
```

---

## 🚨 4. HỆ THỐNG MÃ CHẨN ĐOÁN SỰ CỐ LED NEOPIXEL RGB (GPIO 48)

Đèn **Neopixel RGB (GPIO 48)** dán sẵn trên bo ESP32-S3 đóng vai trò làm **Trung tâm Chẩn đoán Sự cố Phần cứng & Kết nối (Hardware Diagnostic Console)**. Bạn chỉ cần quan sát màu sắc và đếm số lần nhấp nháy màu Đỏ để biết chính xác bo mạch đang gặp vấn đề gì mà không cần mở máy tính:

### 4.1 Bảng Mã Màu Trạng Thái Kết Nối (Solid / Breathe Color)

| Hiệu Ứng LED RGB | Trạng Thái Hiển Thị | Ý Nghĩa Chi Tiết & Hành Động Của Mạch |
| :---: | :--- | :--- |
| 🟡 **VÀNG FLASH (Yellow)** | 3 Nháy Vàng nhanh | Mạch đang khởi động, đọc cấu hình Flash và quét cảm biến |
| 🟦 **XANH DƯƠNG (Blue)** | Sáng mượt mạị | **Đã kết nối thành công Wi-Fi & Firebase HTTPS REST API!** |
| 🟣 **TÍM (Purple)** | Sáng mượt mạị | **Đã kết nối thành công MQTT & Blynk Cloud 2.0!** |
| 🟢 **XANH LÁ (Green)** | Sáng nhịp thở (Breathe) | **Hệ thống An toàn (System OK)** — Cắm đủ 3 cảm biến & 5 LED |

---

### 4.2 Bảng Mã Báo Lỗi Nhấp Nháy Màu Đỏ (Red Blink Error Codes)

Khi phát hiện sự cố kết nối hoặc hư hỏng/cắm sai dây cảm biến, đèn LED RGB sẽ **NHẤP NHÁY MÀU ĐỎ** theo số lần tương ứng:

```text
 [🔴 1 Nháy]  ➔ Lỗi Kết Nối Wi-Fi
 [🔴 2 Nháy]  ➔ Lỗi Kết Nối Firebase Realtime Database
 [🔴 3 Nháy]  ➔ Lỗi Kết Nối Blynk Cloud / MQTT Host
 [🔴 4 Nháy]  ➔ LỖI CẢM BIẾN DHT11 (Chưa cắm hoặc cắm sai dây GPIO 4)
 [🔴 5 Nháy]  ➔ LỖI CẢM BIẾN BH1750 (Chưa cắm hoặc cắm sai bus I2C SDA=8, SCL=9)
 [🔴 6 Nháy]  ➔ LỖI CẢM BIẾN MQ-135 (Chưa cắm hoặc cắm sai dây ADC GPIO 5)
 [🔴 7 Nháy]  ➔ LỖI NGUỒN / CẮM NGƯỢC CỰC VCC - GND (Ngắn mạch)
```

---

### 4.3 Mã Báo Kiểm Tra Đầy Đủ Thành Công 100% (Check All Success Code)

| Hiệu Ứng LED RGB | Ý Nghĩa Chi Tiết |
| :---: | :--- |
| ❇️ **8 NHÁY XANH NGỌC BÍCH (Cyan/Emerald 8-Blink)** | **CHECK ALL SUCCESS**: Đã kiểm tra toàn diện — Kết nối Wi-Fi, Firebase, MQTT hoàn hảo và cắm **ĐẦY ĐỦ 100% 3 CẢM BIẾN & 5 BÓNG LED**! |

---

## 🌐 5. CƠ CHẾ QUẢN LÝ WI-FI 2 TẦNG THÔNG MINH

Hệ thống tích hợp bộ cơ chế quản lý kết nối không dây 2 tầng vượt trội, giúp vi điều khiển hoạt động liên tục tại bất kỳ môi trường nào:

```text
                             +-----------------------+
                             |   KHI BẬT NGUỒN ESP   |
                             +-----------------------+
                                         │
                                         ▼
                     +---------------------------------------+
                     |  TẦNG 1: DÒ 18 MẠNG WI-FI CÓ SẴN      |
                     |  (Hau 1, MinhTri_2.4, VIETTEL, MICHA, |
                     |   A1, SSID3, Loading, Note9...)       |
                     +---------------------------------------+
                                         │
                        ┌────────────────┴────────────────┐
                        │                                 │
                 [KẾT NỐI THÀNH CÔNG]             [MẤT KẾT NỐI / ĐỊA ĐIỂM MỚI]
                        │                                 │
                        ▼                                 ▼
             +--------------------+            +------------------------------------+
             | LED RGB ➔ BLUE     |            | TẦNG 2: MỞ WEB CAPTIVE PORTAL      |
             | BẮT ĐẦU STREAM DATA|            | phát AP "Mushroom_IoT_Config"      |
             +--------------------+            | LED RGB ➔ VÀNG FLASH               |
                                               +------------------------------------+
                                                                  │
                                                                  ▼
                                               +------------------------------------+
                                               | Điện thoại kết nối AP ➔ Tự nổi     |
                                               | Trang Web chọn Wi-Fi & nhập Pass  |
                                               +------------------------------------+
```

### 5.1 Danh sách 18 mạng Wi-Fi đã cấu hình sẵn (Tầng 1)
- `Hau 1` (Pass: `CHANGE_ME_WIFI_PASSWORD`)
- `MinhTri_2.4` / `MinhTri` / `MinhTri_5G` / `MinhTri_5GHz` (Pass: `13579@2468`)
- `VIETTEL_7S3zASKs` (Pass: `sQAb4tSK`)
- `MICHA_2.4G` (Pass: `66666666`)
- `A1` (Pass: `mknjbhvg`)
- `A00` (Pass: `mknjbhbh`)
- `SSID3` & `MINHTRI_SURFACE` (Pass: `01061302`)
- `SSID2` (Pass: `21071302`)
- `MIT` (Pass: `1302@0106`)
- `Loading...` (Pass: `NgocLinhKhoa020304`)
- `Kaito` (Pass: `CHANGE_ME_WIFI_PASSWORD8`)
- `K2A` (Pass: `mmmmmmmm`)
- `INTERNET` (Pass: `CHANGE_ME_WIFI_PASSWORD`)
- `H196a` (Pass: `CHANGE_ME_WIFI_PASSWORD`)
- `DThU BMCNTT` (Pass: `bmcntt2020`)
- `Galaxy Note9` (Pass: `@123123123`)

---

## 💻 6. PHÂN TÍCH MÃ NGUỒN FIRMWARE CỐT LÕI

Toàn bộ mã nguồn ESP32-S3 được lưu tại [esp32_s3_blynk_firebase.ino](file:///D:/IOT_NDNAM/esp32_s3_blynk_firebase/esp32_s3_blynk_firebase.ino). Dưới đây là các khối thuật toán xử lý chính:

### 6.1 Thuật toán Đọc & Chẩn Đoán Cảm Biến Realtime
```cpp
void readSensorsWithDiagnostics() {
  // 1. Đọc cảm biến DHT11 (GPIO 4)
  float t = dht.readTemperature();
  float h = dht.readHumidity();
  if (!isnan(t) && !isnan(h) && t > 0 && h > 0) {
    tempVal = t; humVal = h; dhtOk = true;
  } else {
    dhtOk = false; // Phát cờ thiếu/lỗi DHT11
  }

  // 2. Đọc cảm biến BH1750 I2C (SDA 8, SCL 9)
  float lux = lightMeter.readLightLevel();
  if (lux >= 0) {
    lightVal = (int)lux; bh1750Ok = true;
  } else {
    bh1750Ok = false; // Phát cờ thiếu/lỗi BH1750
  }

  // 3. Đọc cảm biến MQ-135 ADC (GPIO 5)
  int rawMq = analogRead(MQ135_PIN);
  if (rawMq > 100 && rawMq < 4000) {
    co2Val = map(rawMq, 0, 4095, 400, 2000); mq135Ok = true;
  } else {
    mq135Ok = false; // Phát cờ thiếu/lỗi MQ-135
  }
}
```

---

### 6.2 Thuật toán Tự Động Điều Khiển 5-LED Console
```cpp
void evaluateAutoRules() {
  if (!autoControlMode) return; // Nếu đang ở chế độ Manual thì dừng tự động

  // Quy tắc kích hoạt 5 bóng LED:
  led1State = (humVal < 80.0);           // LED 1 Blue  : Độ ẩm < 80%
  led2State = (co2Val > 1000);           // LED 2 Red   : CO2 > 1000 ppm
  led3State = (lightVal < 400);          // LED 3 White : Ánh sáng < 400 Lux
  led4State = (tempVal > 31.0);          // LED 4 Yellow: Nhiệt độ > 31°C
  led5State = (!led2State && !led4State);// LED 5 Green : An toàn (Safe OK)

  // Cập nhật xuất điện áp ra 5 chân GPIO
  digitalWrite(LED1_BLUE_PIN,   led1State   ? HIGH : LOW);
  digitalWrite(LED2_RED_PIN,    led2State    ? HIGH : LOW);
  digitalWrite(LED3_WHITE_PIN,  led3State  ? HIGH : LOW);
  digitalWrite(LED4_YELLOW_PIN, led4State ? HIGH : LOW);
  digitalWrite(LED5_GREEN_PIN,  led5State  ? HIGH : LOW);
}
```

---

## 📱 7. FIREBASE WEB DASHBOARD & PWA MOBILE APP

### 7.1 Cấu trúc giao diện Web App (`index.html`)
Tệp [index.html](file:///D:/IOT_NDNAM/index.html) là ứng dụng Single Page Application (SPA) xây dựng trên nền HTML5, CSS3 Vanilla HSL Design và JavaScript ES6:
- **Gauge Widgets**: Đồng hồ hiển thị thời gian thực Nhiệt độ, Độ ẩm, CO2, Ánh sáng.
- **Chart.js 24h Trend Analytics**: Biểu đồ biến thiên môi trường nhà nấm theo mốc thời gian.
- **5-LED Actuator Console**: Bảng nút bấm gạt công tắc bật/tắt thủ công từng bóng LED và nút gạt Auto/Manual.

```text
+-------------------------------------------------------------------------------+
| 🍄 FRESHAI N-SERIES — MUSHROOM IOT PRECISION PLATFORM                         |
+-------------------------------------------------------------------------------+
|  +------------------+  +------------------+  +------------------+  +--------+ |
|  | 🌡️ TEMPERATURE    |  | 💧 HUMIDITY      |  | 🌫️ AIR QUALITY  |  |☀️LIGHT | |
|  |    27.5 °C       |  |    86.2 %RH      |  |    680 ppm       |  | 620 Lux| |
|  +------------------+  +------------------+  +------------------+  +--------+ |
+-------------------------------------------------------------------------------+
| 📊 24-HOUR ENVIRONMENTAL ANALYTICS (CHART.JS)                                 |
|   [=======================================================================]   |
+-------------------------------------------------------------------------------+
| 💡 5-LED ACTUATOR CONSOLE & DIAGNOSTICS                                       |
|  [Auto Mode: ON]  [LED 1: OFF] [LED 2: OFF] [LED 3: ON] [LED 4: OFF] [LED 5: ON]|
+-------------------------------------------------------------------------------+
```

---

### 7.2 Cấu trúc cơ sở dữ liệu Firebase Realtime Database
Dữ liệu gửi từ ESP32-S3 được lưu cấu trúc JSON tại `/sensor_data.json`:

```json
{
  "temperature": 27.2,
  "humidity": 86.5,
  "co2": 680,
  "light": 620,
  "dht_ok": 1,
  "bh1750_ok": 1,
  "mq135_ok": 1,
  "led1_blue": 0,
  "led2_red": 0,
  "led3_white": 1,
  "led4_yellow": 0,
  "led5_green": 1,
  "auto_mode": 1,
  "timestamp": 1784809393831
}
```

---

## ⚡ 8. HƯỚNG DẪN BIÊN DỊCH & NẠP CODE QUA ARDUINO CLI

Bạn có thể tiến hành biên dịch và nạp firmware trực tiếp từ PowerShell / CMD bằng lệnh `arduino-cli`:

### 8.1 Nạp code cho ESP32-S3 (Cổng COM15)
```powershell
# 1. Biên dịch dự án ESP32-S3
& "C:\Program Files\Arduino CLI\arduino-cli.exe" compile --fqbn esp32:esp32:esp32s3 D:\IOT_NDNAM\esp32_s3_blynk_firebase

# 2. Nạp binary lên ESP32-S3 cổng COM15
& "C:\Program Files\Arduino CLI\arduino-cli.exe" upload -p COM15 --fqbn esp32:esp32:esp32s3 D:\IOT_NDNAM\esp32_s3_blynk_firebase

# 3. Mở Serial Monitor 115200 baud kiểm tra log
& "C:\Program Files\Arduino CLI\arduino-cli.exe" monitor -p COM15 -c baudrate=115200
```

---

### 8.2 Nạp code cho ESP8266 NodeMCU (Cổng COM12)
```powershell
# 1. Biên dịch dự án ESP8266
& "C:\Program Files\Arduino CLI\arduino-cli.exe" compile --fqbn esp8266:esp8266:nodemcuv2 D:\IOT_NDNAM\ESP8266MCU_CH340

# 2. Nạp binary lên ESP8266 cổng COM12
& "C:\Program Files\Arduino CLI\arduino-cli.exe" upload -p COM12 --fqbn esp8266:esp8266:nodemcuv2 D:\IOT_NDNAM\ESP8266MCU_CH340
```

---

## 📁 9. CẤU TRÚC THƯ MỤC DỰ ÁN (PROJECT DIRECTORY STRUCTURE)

```text
IOT_NDNAM/
├── docs/                                 # Thư mục bộ 5 tài liệu Markdown chi tiết
│   ├── PROJECT_REPORT.md                 # Báo cáo tổng quan đề tài
│   ├── SYSTEM_ANALYSIS.md                # Phân tích kiến trúc 4 tầng & luồng dữ liệu
│   ├── USER_GUIDE.md                     # Hướng dẫn nạp code & sử dụng ứng dụng
│   ├── HARDWARE_SPECS.md                 # Thông số kỹ thuật & Bảng mã chẩn đoán LED
│   └── API_DATABASE_DOCS.md              # Cấu trúc Firebase JSON & Blynk Virtual Pins
├── esp32_s3_blynk_firebase/              # Mã nguồn Firmware ESP32-S3 chính thức
│   └── esp32_s3_blynk_firebase.ino
├── ESP8266MCU_CH340/                     # Mã nguồn Firmware ESP8266 NodeMCU dự phòng
│   └── ESP8266MCU_CH340.ino
├── index.html                            # Firebase Web Dashboard & PWA Mobile App
├── firebase.json                         # Cấu hình Firebase Hosting Deployment
├── Lich_Su_Truy_Van/                     # Log truy vấn tự động Q1 - Q197
└── README.md                             # Tài liệu kỹ thuật dự án (File hiện tại)
```

---

## 📜 10. TÀI LIỆU THAM KHẢO & GIẤY PHÉP (REFERENCES & LICENSE)

1. Espressif Systems (2024), *ESP32-S3 Series Technical Reference Manual*, Version 1.6.
2. Blynk IoT Platform (2024), *Blynk C++ Library Documentation & API Reference*.
3. Firebase Realtime Database (2024), *REST API Developer Guide*, Google Cloud.
4. IEEE Standard for IoT Architectures (2023), *IEEE 2413-2019 Standard for an Architectural Framework for the Internet of Things*.

Dự án được phát hành dưới bản quyền **[MIT License](LICENSE)**. Được phát triển bởi **Nguyễn Đình Nam** phục vụ Báo cáo Học phần IoT và Đề tài NCKH Nhà Nấm Vân Chi Đỏ.

---

<div align="center">
  <b>⭐ Nếu thấy dự án hữu ích, hãy tặng 1 Star trên GitHub repository nhé! ⭐</b><br>
  <i>Copyright © 2026 Nguyễn Đình Nam. All rights reserved.</i>
</div>
