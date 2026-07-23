# Q121: Sửa triệt để lỗi Byte Order Mark (BOM) làm ngắt chữ trong tệp Batch CMD

## 1. Yêu cầu của người dùng
Người dùng thực thi `./build_and_flash.bat` từ PowerShell 7.6.3 bị các lỗi cắt từ kỳ quặc:
`'ocal' is not recognized...` (từ `setlocal`)
`'o' is not recognized...` (từ `echo`)
`'xist' is not recognized...` (từ `if exist`)

## 2. Nguyên nhân kỹ thuật chuyên sâu (Root Cause):
- File `.bat` trước đây bị mã hóa **UTF-8 với BOM / UTF-16 LE**. Khi chạy qua `cmd.exe` hoặc PowerShell 7, ký tự BOM ẩn đứng đầu dòng làm trình thông dịch CMD cắt mất 2-3 chữ cái đầu tiên của câu lệnh, làm `setlocal` bị biến thành `ocal`, `echo` biến thành `o`, `if exist` biến thành `xist`!

## 3. Giải pháp khắc phục triệt để:
1. Đã ghi đè file [build_and_flash.bat](file:///D:/IOT_NDNAM/ESP8266MCU_CH340/build_and_flash.bat) dưới dạng **ASCII / Standard UTF-8 No BOM** tối giản 100%.
2. Đã tạo file script PowerShell 7 chuyên dụng [flash.ps1](file:///D:/IOT_NDNAM/ESP8266MCU_CH340/flash.ps1) giúp bạn chạy trực tiếp bằng lệnh `.\flash.ps1` ngay trong cửa sổ **PowerShell 7.6.3** hiện tại!

## 4. Kết quả
Sửa hoàn toàn lỗi ngắt từ BOM.
