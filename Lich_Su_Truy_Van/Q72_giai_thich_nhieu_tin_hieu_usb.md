# Truy vấn Q72: Giải thích lỗi nhiễu tín hiệu vi sai USB (D+/D-) và hướng dẫn chống nhiễu vật lý

## Câu hỏi của người dùng
Người dùng báo log Dashboard có log sự kiện là `Streaming live video...` nhưng số frame nhận được bằng 0 và không có lỗi USB hiển thị trên giao diện. Tuy nhiên log monitor serial báo lỗi ngầm `Enqueue URB error: ESP_ERR_INVALID_STATE` ngay sau khi mở stream.

## Suy nghĩ (Thinking) của Agent
- **Phân tích bản chất lỗi**:
  - Lỗi `Enqueue URB error: ESP_ERR_INVALID_STATE` xảy ra chỉ 630ms sau khi stream mở thành công.
  - Lúc chưa stream, camera chỉ trao đổi dữ liệu điều khiển rất ít, tín hiệu vi sai qua dây jumper dài vẫn truyền được.
  - Khi bắt đầu stream, dữ liệu video Isochronous bắn liên tục với tần số cao (12 Mbps). Đường truyền USB vi sai yêu cầu trở kháng ~90 Ohm ổn định.
  - Các dây jumper rời, dài, mỏng và không được xoắn đôi sẽ hoạt động như ăng-ten hút nhiễu (đặc biệt là nhiễu phát ra từ sóng phát WiFi công suất cao của chính ESP32-S3). Sự méo dạng tín hiệu gây ra lỗi CRC hàng loạt.
  - USB Host của ESP32-S3 phát hiện lỗi bus nghiêm trọng nên tự động khóa cứng endpoint để bảo vệ, dẫn tới lỗi `Invalid State`.
- **Cách khắc phục về mặt vật lý**:
  - Người dùng **phải tối ưu lại đường dây tín hiệu**:
    1. **Rút ngắn dây tối đa**: Giảm chiều dài dây tín hiệu D+ (Xanh lá) và D- (Trắng) từ camera vào board ESP32-S3 xuống dưới 10cm. Tránh cắm qua các dây jumper testboard dài/lỏng lẻo.
    2. **Xoắn đôi D+ và D-**: Xoắn chặt dây Xanh lá và Trắng vào nhau để triệt tiêu nhiễu điện từ.
    3. **Mối nối GND chất lượng**: Hàn chắc chắn GND của camera vào GND của ESP32, dây GND nên to và ngắn nhất có thể.

## Câu trả lời cuối cùng
Giải thích chi tiết cho người dùng về hiện tượng nhiễu tín hiệu vi sai USB Full Speed ở tần số cao khi bắt đầu truyền video, khiến USB Host khóa cổng (Invalid State). Hướng dẫn họ cách tối ưu vật lý: rút ngắn dây, xoắn đôi dây D+/D- và gia cố mối nối GND.
