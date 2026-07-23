# Q119: Khắc phục lỗi PATH PowerShell và Chuẩn hóa File Batch ASCII 100%

## 1. Yêu cầu của người dùng
Khắc phục lỗi không tìm thấy `powershell` và `arduino-cli`.

## 2. Kết quả dò tìm vị trí thực tế của `arduino-cli.exe` trên hệ thống:
Đã quét thấy 2 vị trí chính xác của `arduino-cli` trên máy tính Windows của bạn:
1. `C:\Program Files\Arduino CLI\arduino-cli.exe`
2. `C:\Users\user\AppData\Local\Programs\arduino-ide\resources\app\lib\backend\resources\arduino-cli.exe`

## 3. Giải pháp nâng cấp:
- Cập nhật file [build_and_flash.bat](file:///D:/IOT_NDNAM/ESP8266MCU_CH340/build_and_flash.bat) tự động chọn 1 trong 2 tệp thực thi `arduino-cli.exe` ở trên.
- Đã cài đặt tự động 2 thư viện `WiFiManager` v2.0.17 và `Blynk` v1.3.2 cho `arduino-cli`.
- Chạy trực tiếp thuần mã ASCII không cần tới PowerShell hay biến môi trường `%PATH%`, tránh 100% các lỗi thông dịch dòng lệnh.

## 4. Kết quả
Hoàn thiện script nạp tự động bằng Arduino CLI.
