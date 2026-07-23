# Truy vấn Q62: Kiểm tra trạng thái Device Manager và cổng COM trên Windows

## Câu hỏi của người dùng
"Microsoft Windows [Version 10.0.26200.8737]"

## Suy nghĩ (Thinking) của Agent
- Người dùng dán phiên bản hệ điều hành Windows đang chạy.
- Máy tính của người dùng đang sử dụng Windows 11 (Insider Preview build 26200).
- Agent có thể hướng dẫn người dùng cách mở Device Manager trên Windows để xem trực tiếp danh sách "Ports (COM & LPT)". Việc này giúp xác định xem thiết bị khi cắm vào máy tính có hiện màu vàng (thiếu driver), hoặc hiện tên thiết bị khác không, hoặc hoàn toàn không có phản ứng gì (do cáp sạc hỏng hoặc cắm sai cổng).
- Đầu tiên, ghi log truy vấn, sau đó trả lời hướng dẫn kiểm tra Device Manager.

## Giải pháp thực hiện
- Hướng dẫn các bước mở Device Manager (`devmgmt.msc`) trên Windows để kiểm tra trực tiếp.
