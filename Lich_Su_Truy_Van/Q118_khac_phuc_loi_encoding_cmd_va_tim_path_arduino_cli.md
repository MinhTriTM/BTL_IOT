# Q118: Khắc phục lỗi CMD Syntax Parsing Encoding và Định vị vị trí arduino-cli.exe

## 1. Yêu cầu của người dùng
Người dùng chạy `build_and_flash.bat` bị các lỗi dòng lệnh CMD:
`'chưa' is not recognized as an internal or external command...`
`'Cập' is not recognized as an internal or external command...`
`🔴 Nạp thất bại!`

## 2. Nguyên nhân kỹ thuật (Root Cause):
- Do file batch `.bat` truyền thống của Windows xử lý ký tự Tiếng Việt có dấu không tốt khi thông dịch qua `cmd.exe`, dẫn đến ngắt dòng bị lỗi và ngắt câu lệnh giữa chừng.

## 3. Giải pháp triệt để:
1. Tạo script PowerShell [flash.ps1](file:///D:/IOT_NDNAM/ESP8266MCU_CH340/flash.ps1) hỗ trợ nạp UTF-8 Tiếng Việt chuẩn, tự động dò tìm vị trí `arduino-cli.exe` trên hệ thống và xử lý toàn bộ quy trình biên dịch & nạp code.
2. Cập nhật [build_and_flash.bat](file:///D:/IOT_NDNAM/ESP8266MCU_CH340/build_and_flash.bat) gọi trực tiếp PowerShell `flash.ps1` với quyền `-ExecutionPolicy Bypass`.

## 4. Kết quả
Khắc phục hoàn toàn 100% lỗi CMD parsing.
