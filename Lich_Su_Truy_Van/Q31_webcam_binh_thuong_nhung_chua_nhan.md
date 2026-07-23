# Lịch sử Truy vấn: Q31_webcam_binh_thuong_nhung_chua_nhan

## 1. Câu hỏi của người dùng
"web cam bình thường" (Xác nhận Webcam hoạt động tốt trên máy tính, không bị hỏng)

## 2. Suy nghĩ (Thinking) của Agent
- **Phân tích hiện trạng**:
  - Webcam hoạt động bình thường trên máy tính -> Loại trừ khả năng hỏng Webcam.
  - Kết nối vật lý và nguồn cấp đều báo pass -> Loại trừ đứt dây cơ bản.
  - Tuy nhiên, đèn LED RGB vẫn báo màu **Xanh lá cây (Green)**. 
- **Lý luận kỹ thuật sâu**:
  - Đèn báo màu Xanh lá cây nghĩa là hàm `uvc_event_cb` (sự kiện kết nối thiết bị USB) chưa bao giờ được gọi. Nói cách khác, ESP32-S3 hoàn toàn chưa biết có thiết bị cắm vào cổng USB Host của nó ở mức vật lý (Hardware connection/enumeration).
  - Có hai khả năng cốt lõi còn lại:
    1. **Xung đột cổng USB Native (Theo Q30)**: Người dùng vẫn đang cắm cáp USB máy tính vào cổng Native USB phía dưới của board YD-ESP32-S3 để cấp nguồn hoặc debug. Điều này làm tê liệt đường truyền GPIO19/20 từ hàng rào pin sang Webcam. Cổng phía dưới bắt buộc phải **để trống hoàn toàn**.
    2. **Lỗi nối chung đất (GND)**: Người dùng khẳng định "chân đều pass", nhưng đôi khi họ hiểu lầm là nối dây GND của Webcam vào ESP32 là đủ, trong khi nguồn ngoài 5V cấp cho Webcam lại là một nguồn hoàn toàn độc lập (ví dụ củ sạc thứ 2) và cực Âm của nguồn đó chưa được nối chung với GND của ESP32.
- **Giải pháp**:
  - Hỏi rõ xem người dùng đang cắm cáp nguồn vào cổng nào trên ESP32-S3 (UART - cổng trên, hay Native - cổng dưới).
  - Yêu cầu họ chụp ảnh cách đấu nối hoặc mô tả chi tiết để xác định chính xác lỗi đấu nối.

## 3. Câu trả lời cuối cùng
(Phản hồi yêu cầu người dùng xác nhận việc giải phóng cổng Native USB và kiểm tra kết nối GND chung của nguồn ngoài)
