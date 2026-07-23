# Truy vấn Q66: Tìm kiếm ID chính xác của gói arduino-cli trên winget

## Câu hỏi của người dùng
Yêu cầu cài đặt arduino-cli, tuy nhiên lệnh cài gói `Arduino.ArduinoCLI` báo lỗi không tìm thấy gói.

## Suy nghĩ (Thinking) của Agent
- **Phân tích lỗi**: Winget báo `No package found matching input criteria` cho ID `Arduino.ArduinoCLI`.
- **Giải pháp**:
  - Chạy lệnh `winget search Arduino` để tìm toàn bộ các package chứa từ khóa "Arduino" trên hệ thống.
  - Từ kết quả đó, ta sẽ lấy được ID chính xác của Arduino CLI (ví dụ: có thể là `Arduino.CLI` hoặc `Arduino.Arduino-CLI` hoặc tên tương tự).
  - Tiến hành cài đặt theo ID đúng đó.

## Giải pháp thực hiện
- Chạy lệnh `winget search Arduino` qua `run_command`.
