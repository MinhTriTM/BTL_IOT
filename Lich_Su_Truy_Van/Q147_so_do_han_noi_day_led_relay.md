# Q147: Hướng Dẫn Hàn Nối Dây Bóng LED Mô Phỏng 4 Rơ-le Chi Tiết & Sơ Đồ Mạch Điện ESP8266

## 1. Yêu cầu của người dùng
`⚡ ĐIỀU KHIỂN THIẾT BỊ NHÀ NẤM áp dụng môn phỏng với bóng led thì sao cho thông tin cho biết cần hàn vào đâu và cần gì, có sơ đồ cho hệ thống...`

## 2. Hướng Dẫn Chi Tiết Linh Kiện & Vị Trí Hàn/Nối Dây (ESP8266 NodeMCU CH340)

### 📦 A. Danh Sách Linh Kiện Cần Chuẩn Bị Mô Phỏng:
1. **Bo mạch điều khiển**: 1x NodeMCU ESP8266 CH340 (Cổng `COM11`, nạp qua cáp Micro-USB).
2. **Bóng LED mô phỏng 4 Rơ-le**:
   - 🔴 **LED 1 (Đỏ)**: Mô phỏng Quạt thông gió.
   - 🟢 **LED 2 (Xanh lá)**: Mô phỏng Máy phun sương.
   - 🟡 **LED 3 (Vàng)**: Mô phỏng Đèn quang hợp.
   - 🔵 **LED 4 (Xanh dương)**: Mô phỏng Tưới nhỏ giọt.
3. **Điện trở bảo vệ**: 4x Điện trở $220\Omega$ (để nối tiếp tránh cháy LED).
4. **Cảm biến**: 1x Cảm biến DHT22 (đo Nhiệt độ & Độ ẩm) + Điện trở $10k\Omega$.
5. **Dụng cụ nối mạch**: Testboard (Breadboard), dây cắm bus đực-cái hoặc mỏ hàn chì + thiếc hàn.

---

### 🔌 B. Bảng Chỉ Dẫn Hàn / Cắm Chân Chi Tiết (ESP8266 Pinout Mapping):

| Tên Thiết Bị Mô Phỏng | Chân Chân ESP8266 (PCB) | Chân GPIO | Cách Hàn / Nối Dây Chi Tiết |
| :--- | :--- | :--- | :--- |
| 🌀 **LED 1 (Quạt gió)** | **D1** | `GPIO5` | Chân D1 ➔ Điện trở $220\Omega$ ➔ Chân Dương (+) LED 1 Đỏ ➔ Chân Âm (-) LED 1 vào **GND** |
| 💦 **LED 2 (Phun sương)** | **D2** | `GPIO4` | Chân D2 ➔ Điện trở $220\Omega$ ➔ Chân Dương (+) LED 2 Xanh lá ➔ Chân Âm (-) LED 2 vào **GND** |
| 💡 **LED 3 (Đèn sáng)** | **D5** | `GPIO14` | Chân D5 ➔ Điện trở $220\Omega$ ➔ Chân Dương (+) LED 3 Vàng ➔ Chân Âm (-) LED 3 vào **GND** |
| 🌧️ **LED 4 (Tưới nước)** | **D6** | `GPIO12` | Chân D6 ➔ Điện trở $220\Omega$ ➔ Chân Dương (+) LED 4 Xanh dương ➔ Chân Âm (-) LED 4 vào **GND** |
| 🌡️ **Cảm biến DHT22** | **D7** | `GPIO13` | Chân VCC ➔ **3V3**, Chân Data ➔ **D7**, Chân GND ➔ **GND** |

---

### 🎨 C. Sơ Đồ Mạch Điện Đồ Họa Chi Tiết (Circuit Schematic):

```
       +-------------------------------------------------------+
       |             NodeMCU ESP8266 CH340 (COM11)            |
       +-------------------------------------------------------+
          |         |         |         |         |       |
         [D1]      [D2]      [D5]      [D6]      [D7]    [GND]
          |         |         |         |         |       |
        220Ω      220Ω      220Ω      220Ω     DHT22     Common
          |         |         |         |       Data      Ground
          v         v         v         v         |       |
       (LED1-🔴) (LED2-🟢) (LED3-🟡) (LED4-🔵)    |       |
        Quạt     PhunSương ĐènQuangTướiNước       |       |
          |         |         |         |         |       |
          +---------+---------+---------+---------+-------+ ➔ GND
```

## 3. Trạng thái Trực tuyến:
Bổ sung Sơ đồ hàn nối dây LED/Relay vào Module 8 trên Web Console và Deploy lên Firebase Cloud Server.
