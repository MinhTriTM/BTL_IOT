# Truy vấn Q56: Phát hiện mất kết nối cổng COM nạp và hướng dẫn cắm cáp

## Câu hỏi của người dùng
"đã cắp nguồn ngoài 5v a2 vào + của riêng cam không vào mạch esp, đã hàn gnd vào gnd mạch, hiện ở dthu. check all"

## Suy nghĩ (Thinking) của Agent
- **Phân tích log biên dịch/nạp**:
  - Lệnh nạp `pio run -t upload` báo lỗi: `Could not open COM13, the port is busy or doesn't exist.`
- **Phân tích thiết bị hệ thống**:
  - Chạy lệnh tìm kiếm cổng COM trên Windows và PlatformIO (`pio device list`) cho thấy: Máy tính chỉ nhận diện được các cổng Bluetooth ảo (COM3, COM4, COM6, COM7, COM8, COM9). Cổng COM13 (hoặc bất kỳ chip USB Serial CH343/CH340 nào của ESP32-S3) hoàn toàn biến mất.
- **Nguyên nhân**:
  - Người dùng vừa thực hiện hàn dây cho camera và chuyển địa điểm (sang mạng dthu). Có thể họ đã rút cáp nạp USB nối ESP32 với máy tính ra hoặc cắm lỏng lẻo, hoặc chỉ cấp nguồn cho ESP32 bằng củ sạc/pin mà chưa cắm kết nối dữ liệu với máy tính.
  - Do firmware hiện tại trên ESP32 vẫn cấu hình WiFi là `"Hau 1"`, khi ở mạng `"DThU STAFF"`, thiết bị sẽ không thể kết nối mạng và người dùng không thể vào Dashboard.
  - Ta bắt buộc phải nạp lại code mới có cấu hình WiFi `"DThU STAFF"`. Để làm điều này, người dùng phải cắm cáp USB nối cổng UART (cổng USB phía trên của board ESP32-S3) vào máy tính.

## Câu trả lời cuối cùng
Báo cáo cho người dùng biết máy tính không phát hiện thấy board ESP32-S3 (mất kết nối cổng COM). Hướng dẫn họ cắm lại cáp USB kết nối cổng UART của ESP32 với máy tính để nhận diện lại cổng COM, giúp ta nạp cấu hình WiFi `"DThU STAFF"` mới vào.
