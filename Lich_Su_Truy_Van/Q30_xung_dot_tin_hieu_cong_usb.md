# Lịch sử Truy vấn: Q30_xung_dot_tin_hieu_cong_usb

## 1. Câu hỏi của người dùng
"đều pass" (Khẳng định chắc chắn tất cả kết nối vật lý, nguồn, thông mạch đều đã đạt chuẩn và chính xác)

## 2. Suy nghĩ (Thinking) của Agent
- **Phân tích hiện trạng**:
  - Người dùng khẳng định 100% các kết nối vật lý đều đã pass (không ngược dây, thông mạch tốt, nguồn 5V ổn định).
  - Nhưng ESP32-S3 vẫn không nhận diện được Webcam (đèn báo xanh lá cây).
- **Phân tích cấu trúc phần cứng của bo mạch YD-ESP32-S3**:
  - Bo mạch YD-ESP32-S3 có **2 cổng USB Type-C**:
    1. Cổng **UART** (phía trên, nối với chip nạp CH340): Dùng để nạp code và truyền log Serial lên máy tính (đang nhận là COM13).
    2. Cổng **Native USB** (phía dưới): Kết nối trực tiếp với đường tín hiệu của chip ESP32-S3 tại chân **GPIO19 (D-)** và **GPIO20 (D+)**.
  - Đồng thời, các chân **GPIO19 và GPIO20 cũng được đưa ra hàng rào pin bên ngoài** để người dùng đấu nối dây thủ công.
  - **Vấn đề xung đột tín hiệu**:
    * Nếu người dùng đang cắm cáp USB máy tính vào cổng **Native USB (cổng dưới)** để cấp nguồn, đường tín hiệu GPIO19 và GPIO20 của ESP32-S3 sẽ bị nối thẳng tới máy tính.
    * Khi người dùng đấu nối thủ công thêm dây dữ liệu của Webcam (Xanh/Trắng) vào chân 19/20 trên hàng rào pin, đường tín hiệu sẽ bị **đấu song song và xung đột trực tiếp** giữa USB máy tính và USB Webcam. Chip ESP32-S3 sẽ bị nhiễu loạn và không thể nhận dạng được Webcam.
- **Giải pháp khắc phục**:
  - Máy tính hoặc nguồn cấp **chỉ được cắm vào cổng UART (cổng trên)** để cấp nguồn và debug log.
  - Cổng **Native USB (cổng dưới) phải được để trống hoàn toàn**, không cắm bất kỳ sợi cáp nào vào đó, để đường tín hiệu GPIO19/GPIO20 trên hàng rào pin dành trọn vẹn cho việc giao tiếp với Webcam.

## 3. Câu trả lời cuối cùng
(Giải thích hiện tượng xung đột cổng Native USB trên board YD-ESP32-S3 và hướng dẫn người dùng kiểm tra cách cắm cáp nguồn vào board)
