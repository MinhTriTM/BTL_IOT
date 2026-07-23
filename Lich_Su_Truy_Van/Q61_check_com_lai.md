# Truy vấn Q61: Kiểm tra kết nối cổng COM của ESP32-S3

## Câu hỏi của người dùng
"check com"

## Suy nghĩ (Thinking) của Agent
- Người dùng yêu cầu kiểm tra lại trạng thái kết nối cổng COM của board ESP32-S3 trên máy tính.
- Ta sẽ chạy lệnh `pio device list` trong thư mục `D:\IOT_NDNAM\esp32_camera_yolo` để kiểm tra danh sách cổng serial đang hoạt động.
- Nếu xuất hiện cổng COM của thiết bị (ví dụ COM13 hoặc cổng mới), ta sẽ báo cho người dùng và sẵn sàng tiến hành nạp firmware WiFi trường.

## Giải pháp thực hiện
- Chạy lệnh `pio device list` và thông báo kết quả.
