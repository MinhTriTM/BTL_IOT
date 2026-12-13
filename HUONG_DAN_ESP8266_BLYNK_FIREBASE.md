# HƯỚNG DẪN CHI TIẾT GIẢ LẬP DỮ LIỆU ESP8266 CH340 -> BLYNK IOT & FIREBASE REALTIME

Dự án: **MushroomDiseaseDetection — Hệ Thống Giám Sát Nhà Nấm Vân Chi Đỏ**

---

## 📋 1. DANH SÁCH LINH KIỆN VÀ SƠ ĐỒ ĐẤU NỐI

### Linh kiện phần cứng:
1. **Board vi điều khiển ESP8266 CH340** (NodeMCU v1.0 / ESP-12E Module).
2. **Cáp Micro-USB** kết nối ESP8266 tới PC/Laptop.
3. **Module 4 Relay 5V** (Điều khiển Máy lạnh, Quạt hút, Phun sương, Đèn LED).
4. **Nút nhấn Reset Wi-Fi** (Tùy chọn).

### Sơ đồ chân nối (Pinout Mapping):
| Tên Thiết Bị / Chức Năng | Chân trên ESP8266 NodeMCU | GPIO tương ứng |
|--------------------------|---------------------------|----------------|
| Relay 1 (Máy Lạnh) | **D1** | GPIO 5 |
| Relay 2 (Quạt Hút) | **D2** | GPIO 4 |
| Relay 3 (Phun Sương) | **D5** | GPIO 14 |
| Relay 4 (Đèn LED) | **D6** | GPIO 12 |
| Nút Reset Wi-Fi | **D7** (nối tới GND) | GPIO 13 |

> ⚠️ **LƯU Ý ĐẶC BIỆT KHI CHỈ CÓ LED ĐƠN KHÔNG CÓ TRỞ HẠN DÒNG (RESISTOR)**:
> - **Khuyên dùng**: Cắm trực tiếp các chân D1, D2, D5, D6 vào **Module 4 Relay 5V** (vì trên Module Relay đã tích hợp sẵn trở SMD 1kΩ an toàn tuyệt đối).
> - **Nếu cắm LED đơn rời trực tiếp**: Nên dùng **LED Xanh Dương** hoặc **LED Trắng** ($V_f \approx 3.0V$) để tương thích với điện áp 3.3V của ESP8266 mà không gây sụt áp làm nổ/hỏng chân GPIO.
> - **Mẹo**: Có thể dùng LED tích hợp sẵn dán trên mạch ESP8266 (chân **D0 / GPIO16** hoặc **D4 / GPIO2**).

---

## 🛠️ 2. HƯỚNG DẪN CÀI ĐẶT THƯ VIỆN & NẠP CODE

### Bước 1: Chuẩn bị Arduino IDE
1. Mở **Arduino IDE**.
2. Vào **File** -> **Preferences**, thêm URL sau vào *Additional Boards Manager URLs*:
   `http://arduino.esp8266.com/stable/package_esp8266com_index.json`
3. Vào **Tools** -> **Board** -> **Boards Manager**, tìm kiếm `esp8266` và bấm **Install**.
4. Chọn Board: **Tools** -> **Board** -> **ESP8266 Boards** -> **NodeMCU 1.0 (ESP-12E Module)**.
5. Chọn đúng cổng COM của chip CH340 (ví dụ `COM3`, `COM4`...).

### Bước 2: Cài đặt các Thư viện cần thiết
Vào **Sketch** -> **Include Library** -> **Manage Libraries...**, tìm và cài các thư viện:
- `WiFiManager` (bởi tzapu) — Hỗ trợ Captive Portal tự động khi đứt Wi-Fi.
- `Blynk` (bởi Volodymyr Shymanskyy).

### Bước 3: Nạp Code `esp8266_blynk_firebase.ino`
1. Mở file `esp8266_blynk_firebase.ino` trong Arduino IDE.
2. Bấm **Upload** (Mũi tên chỉ sang phải).

---

## 📶 3. CÁCH HẠỢT ĐỘNG CỦA TRANG CAPTIVE PORTAL (CHỌN SSID & MẬT KHẨU WI-FI)

1. Nếu ESP8266 **chưa có Wi-Fi** hoặc **không kết nối được Wi-Fi cũ**:
   - ESP8266 sẽ tự động bật chế độ **Access Point (AP)**.
   - Tên Wi-Fi phát ra: `Mushroom_IoT_Config`
   - Mật khẩu Wi-Fi AP: `CHANGE_ME_WIFI_PASSWORD`
2. Mở Điện thoại hoặc Máy tính, kết nối tới Wi-Fi `Mushroom_IoT_Config`.
3. Trang Web **Captive Portal** sẽ tự động nảy ra trên màn hình (hoặc truy cập trình duyệt IP `192.168.4.1`).
4. Bấm chọn **Configure WiFi**, danh sách các mạng Wi-Fi xung quanh sẽ hiện ra:
   - Chọn **SSID Wi-Fi** nhà/phòng lab của bạn.
   - Nhập **Password Wi-Fi**.
   - Bấm **Save**.
5. ESP8266 tự động lưu thông tin Wi-Fi vào bộ nhớ Flash (EEPROM) và tiến hành kết nối mạng.

> 💡 **Mẹo Reset Wi-Fi**: Muốn đổi sang Wi-Fi khác, bạn chỉ cần bấm giữ nút nối chân **D7** xuống GND trong 3 giây. ESP8266 sẽ xóa Wi-Fi cũ và mở lại Captive Portal `Mushroom_IoT_Config`.

---

## 🌐 4. KẾT NỐI BLYNK IOT & FIREBASE WEB DASHBOARD

### Thông tin Blynk IoT Cloud đã tích hợp:
- **Template ID**: `TMPL6cOlmYo30`
- **Device Name**: `NhaNam`
- **Auth Token**: `CHANGE_ME_ROTATED_SECRET`
- **Virtual Pins**:
  - `V0`: Nhiệt độ (°C)
  - `V1`: Độ ẩm (%RH)
  - `V2`: Cường độ ánh sáng (lux)
  - `V3`: Nồng độ CO₂ (ppm)
  - `V4`: Trạng thái Wi-Fi Online (1/0)

### Thông tin Firebase Realtime Database đã tích hợp:
- **Project ID**: `mushroomdiseasedetection`
- **Database URL**: `https://mushroomdiseasedetection-default-rtdb.asia-southeast1.firebasedatabase.app`
- **API Key**: `AIzaSyAIrfFI1BfvXG7HkzQXYfwR5OJTqJkWpTo`

---

## 🖥️ 5. KHỞI CHẠY WEB DASHBOARD & PYTHON BRIDGE

### Cách 1: Xem trực tiếp Web Dashboard
Mở file `index.html` bằng trình duyệt Web (Chrome, Edge, Firefox...). Dữ liệu cảm biến từ Firebase Realtime Database sẽ liên tục nhảy trực tiếp mượt mà.

### Cách 2: Chạy Python Bridge (Nếu muốn đồng bộ liên tục từ Blynk Cloud sang Firebase)
Chạy lệnh trong Terminal:
```bash
python blynk_firebase_bridge.py
```
Script sẽ tự động rút dữ liệu từ Blynk REST API mỗi 5 giây và cập nhật trực tiếp lên Firebase Realtime Database.
