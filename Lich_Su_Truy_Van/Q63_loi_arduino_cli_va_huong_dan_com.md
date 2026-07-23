# Truy vấn Q63: Giải thích lỗi arduino-cli và hướng dẫn kiểm tra cổng COM qua Device Manager

## Câu hỏi của người dùng
Người dùng chạy lệnh `arduino-cli` ở thư mục `C:\Users\user` nhưng báo lỗi lệnh không tồn tại:
```
C:\Users\user>arduino-cli board list
'arduino-cli' is not recognized as an internal or external command...
```

## Suy nghĩ (Thinking) của Agent
- Người dùng đang cố gắng liệt kê các cổng COM và thiết bị đang kết nối bằng công cụ `arduino-cli`.
- Lệnh này bị lỗi vì `arduino-cli` chưa được cài đặt hoặc chưa được thêm vào biến môi trường PATH ở thư mục `C:\Users\user`.
- Agent cần giải thích:
  1. Dự án này được xây dựng và nạp bằng công cụ **PlatformIO** (không cần `arduino-cli`).
  2. Ở các turn trước, Agent đã chạy lệnh quét cổng COM của PlatformIO (`pio device list`) trực tiếp trên hệ thống và kết quả trả về là hoàn toàn **không phát hiện thấy cổng USB Serial nào** kết nối với máy tính, chỉ có các cổng Bluetooth ảo.
  3. Để xác minh chính xác lỗi kết nối vật lý, hướng dẫn người dùng mở công cụ quản lý thiết bị trực quan của Windows là **Device Manager** (`devmgmt.msc`). Đây là cách trực quan nhất để xem máy tính có nhận diện được board ESP32-S3 hay không.

## Giải pháp thực hiện
- Hướng dẫn các bước mở Device Manager trên Windows.
- Giải thích các trạng thái hiển thị của cổng COM trong Device Manager để người dùng chuẩn đoán lỗi cáp hoặc cổng cắm.
