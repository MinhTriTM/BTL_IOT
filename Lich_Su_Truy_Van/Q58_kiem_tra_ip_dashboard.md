# Truy vấn Q58: Quét cổng COM và chạy monitor lấy địa chỉ IP Dashboard

## Câu hỏi của người dùng
"đã cắm usb com rồi, có kết nối wifi, cam rồi. ip dasboard là bao nhiêu"

## Suy nghĩ (Thinking) của Agent
- Người dùng báo đã cắm cáp USB COM, thiết bị báo đã kết nối WiFi và camera.
- Có khả năng thiết bị đã tự động kết nối vào điểm phát WiFi di động `"Hau 1"` phát từ điện thoại của người dùng hoặc mạng tương đương.
- Việc cắm cáp USB COM giúp ta có thể kết nối Monitor Serial qua cổng COM này để đọc trực tiếp địa chỉ IP mà thiết bị in ra lúc khởi động hoặc đang chạy.
- Đầu tiên, chạy `pio device list` để tìm cổng COM mới xuất hiện (ví dụ COM13 hoặc cổng khác).
- Sau đó chạy `pio device monitor` để đọc logs, trích xuất IP và thông báo cho người dùng.

## Giải pháp thực hiện
- Chạy `pio device list`.
- Chạy `pio device monitor` thu thập logs.
