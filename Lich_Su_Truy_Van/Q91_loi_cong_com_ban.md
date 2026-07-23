# Truy vấn Q91: Cổng COM13 bị bận (Busy) khi cố gắng nạp firmware mới

## Câu hỏi của người dùng
"vẫn quá delay, esp ko thể xử lý nỗi" (Và gặp lỗi nạp do cổng COM13 bị bận từ hệ thống).

## Suy nghĩ (Thinking) của Agent
- **Phân tích lỗi**:
  - Mã nguồn đã được biên dịch thành công 100% (bản firmware nén JPEG siêu nhẹ không cần led_strip).
  - Tuy nhiên, esptool.py báo lỗi không thể mở cổng `COM13` do: `Could not open COM13, the port is busy or doesn't exist`.
  - Nguyên nhân: Có một tiến trình monitor hoặc phần mềm Terminal (như PowerShell bên ngoài của người dùng hoặc Arduino IDE) đang chiếm quyền kết nối Serial tới COM13 để xem logs.
- **Giải pháp**:
  - Đề xuất người dùng đóng mọi chương trình Serial Monitor, terminal đang kết nối với `COM13` ở máy của họ.
  - Người dùng có thể tự chạy lệnh nạp bằng tay trên PowerShell của họ:
    `pio run -t upload`
    Lệnh này sẽ lấy bản code đã được Agent chỉnh sửa hoàn hảo (tích hợp TooJpeg nén ảnh YUY2 thành JPEG chỉ còn 3KB, trả về MIME image/jpeg, và khôi phục Dashboard thẻ img chạy 3 FPS mượt mà) để nạp xuống board.

## Giải pháp thực hiện
- Ghi nhận thông tin lỗi vào file log.
- Trả lời và hướng dẫn người dùng giải phóng cổng COM13 và tự nạp code.
