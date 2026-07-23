# Truy vấn Q65: Cài đặt công cụ arduino-cli bằng Windows Package Manager (winget)

## Câu hỏi của người dùng
"cài aduino cli PS C:\Users\user> pio device list"

## Suy nghĩ (Thinking) của Agent
- Người dùng yêu cầu cài đặt `arduino-cli` trên máy tính của họ.
- Cách cài đặt sạch sẽ, an toàn và nhanh nhất trên Windows 11 hiện tại là sử dụng **Windows Package Manager (winget)**.
- Gói `Arduino.ArduinoCLI` đã được đăng ký chính thức trên kho ứng dụng của Microsoft/Winget.
- Agent sẽ:
  1. Chạy lệnh `winget install -e --id Arduino.ArduinoCLI --accept-source-agreements --accept-package-agreements` để cài đặt tự động công cụ này. Lệnh này sẽ tải xuống, giải nén và tự động thêm `arduino-cli` vào biến môi trường PATH của hệ thống.
  2. Sau khi cài đặt thành công, khởi chạy một Terminal mới hoặc tải lại biến môi trường PATH để thực thi thử `arduino-cli board list` kiểm tra xem công cụ đã chạy tốt chưa.
  3. Báo cáo kết quả lại cho người dùng.

## Giải pháp thực hiện
- Chạy lệnh cài đặt `winget` qua `run_command`.
