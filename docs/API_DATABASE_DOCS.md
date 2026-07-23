# 🌐 TÀI LIỆU CƠ SỞ DỮ LIỆU & API (API & DATABASE DOCS)
## HỆ THỐNG IOT GIÁM SÁT NHÀ NẤM VÂN CHI ĐỎ

---

### 🔥 1. CẤU TRÚC FIREBASE REALTIME DATABASE

Cơ sở dữ liệu Realtime Database lưu trữ dưới dạng định dạng JSON tại node `/sensor_data.json`:

#### **Mẫu Dữ Liệu JSON (Data Payload Schema)**:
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
  "led3_white": 0,
  "led4_yellow": 0,
  "led5_green": 1,
  "auto_mode": 1,
  "timestamp": 1784809393831
}
```

#### **Mô tả các Trường Dữ Liệu (Field Definitions)**:
- `temperature`: Giá trị nhiệt độ đo từ DHT11 (°C).
- `humidity`: Giá trị độ ẩm tương đối từ DHT11 (%RH).
- `co2`: Nồng độ CO2 đo từ MQ-135 (ppm).
- `light`: Cường độ sáng từ BH1750 (Lux).
- `dht_ok`: Trạng thái chẩn đoán cảm biến DHT11 (`1`: Hoạt động tốt, `0`: Thiếu/Lỗi).
- `bh1750_ok`: Trạng thái chẩn đoán cảm biến BH1750 (`1`: Hoạt động tốt, `0`: Thiếu/Lỗi).
- `mq135_ok`: Trạng thái chẩn đoán cảm biến MQ-135 (`1`: Hoạt động tốt, `0`: Thiếu/Lỗi).
- `led1_blue` -> `led5_green`: Trạng thái bật/tắt của 5 bóng LED tương ứng (`1`: Sáng, `0`: Tắt).
- `auto_mode`: Chế độ hoạt động (`1`: Tự động theo cảm biến, `0`: Điều khiển thủ công).

---

### 📲 2. CẤU HÌNH VIRTUAL PINS TÊN BLYNK IOT CLOUD

| Virtual Pin | Kiểu Dữ Liệu | Hướng Dữ Liệu | Đơn Vị Đo | Chức Năng |
| :--- | :--- | :--- | :--- | :--- |
| **V0** | Float | Read (Sensor -> App) | °C | Đọc Nhiệt độ không khí |
| **V1** | Float | Read (Sensor -> App) | %RH | Đọc Độ ẩm tương đối |
| **V2** | Integer | Read (Sensor -> App) | Lux | Đọc Cường độ sáng |
| **V3** | Integer | Read (Sensor -> App) | ppm | Đọc Nồng độ CO2 |
| **V5** | Integer (0/1) | Read / Write | Switch | Đọc / Điều khiển LED 1 Xanh Dương (Ẩm) |
| **V6** | Integer (0/1) | Read / Write | Switch | Đọc / Điều khiển LED 2 Đỏ (Gas) |
| **V7** | Integer (0/1) | Read / Write | Switch | Đọc / Điều khiển LED 3 Trắng (Chiếu sáng) |
| **V8** | Integer (0/1) | Read / Write | Switch | Đọc / Điều khiển LED 4 Vàng (Nhiệt) |
| **V9** | Integer (0/1) | Read / Write | Switch | Đọc / Điều khiển LED 5 Xanh Lá (Safe OK) |
| **V10** | Integer (0/1) | Read / Write | Switch | Chuyển Chế Độ Tự Động (Auto) / Thủ Công |
