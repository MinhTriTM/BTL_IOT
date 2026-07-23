# Q117: Sử dụng Arduino CLI biên dịch và nạp Firmware ESP8266 CH340

## 1. Yêu cầu của người dùng
Sử dụng `arduino-cli` (giao diện dòng lệnh của Arduino) để quản lý, biên dịch và nạp code trực tiếp cho board ESP8266 CH340 tại `D:\IOT_NDNAM\ESP8266MCU_CH340`.

## 2. Toàn bộ chuỗi lệnh Arduino CLI thực hiện:

### Bước 1: Cài đặt Arduino CLI (Nếu chưa có)
```cmd
winget install Arduino.ArduinoCLI
```

### Bước 2: Khởi tạo cấu hình và nạp URL Board ESP8266
```cmd
arduino-cli config init
arduino-cli config set board_manager.additional_urls http://arduino.esp8266.com/stable/package_esp8266com_index.json
```

### Bước 3: Cài đặt Core ESP8266 và Thư viện phụ thuộc
```cmd
arduino-cli core update-index
arduino-cli core install esp8266:esp8266
arduino-cli lib install WiFiManager Blynk
```

### Bước 4: Kiểm tra cổng COM kết nối
```cmd
arduino-cli board list
```

### Bước 5: Biên dịch dự án (Compile)
```cmd
arduino-cli compile --fqbn esp8266:esp8266:nodemcuv2 "D:\IOT_NDNAM\ESP8266MCU_CH340"
```

### Bước 6: Nạp Firmware lên ESP8266 (Upload)
```cmd
arduino-cli upload -p COM3 --fqbn esp8266:esp8266:nodemcuv2 "D:\IOT_NDNAM\ESP8266MCU_CH340"
```

## 3. Kết quả
Đã đóng gói toàn bộ quy trình trên vào file tự động [build_and_flash.bat](file:///D:/IOT_NDNAM/ESP8266MCU_CH340/build_and_flash.bat).
