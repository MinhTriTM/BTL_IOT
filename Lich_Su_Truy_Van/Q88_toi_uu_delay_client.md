# Truy vấn Q88: Tối ưu hóa chu kỳ kéo ảnh (Client Polling Delay) để triệt tiêu độ trễ hiển thị

## Câu hỏi của người dùng
Người dùng phản hồi: "đây là 2 lần kế nhau nó chỉ hiển thị ra 2 frame thôi," (tức là hình ảnh thực tế trên trình duyệt cập nhật rất chậm, khoảng 3s mới đổi hình 1 lần, dù số frame nhận được ở chip tăng nhanh).

## Suy nghĩ (Thinking) của Agent
- **Phân tích nguyên nhân**:
  - Ở phía Server: Chip ESP32-S3 đang nhận frame liên tục từ camera ở tốc độ 10 FPS và ghi đè dữ liệu mới nhất vào bộ đệm cực kỳ nhanh (do đã bỏ delay 1s và tắt WiFi Power Save).
  - Ở phía Client: Trong Javascript của `dashboard_html`, ta đang đặt:
    ```javascript
    .then(buf => {
        // ... vẽ lên canvas
        setTimeout(fetchFrame, 1000); // Ngủ 1 giây mới fetch tiếp
    })
    ```
    - Việc đặt ngủ cố định `1000ms` sau khi nhận xong ảnh làm giới hạn tốc độ hiển thị tối đa chỉ là 1 FPS (trong điều kiện mạng hoàn hảo trễ 0ms).
    - Trong môi trường mạng WiFi trường học (`DThU STAFF`) có độ trễ phản hồi TCP cao (lên tới 900ms như log ping trước đó), thời gian hoàn tất 1 request fetch `/frame` mất khoảng 1.5s - 2s. Khi cộng thêm `1000ms` ngủ cố định của Javascript, chu kỳ hiển thị thực tế bị kéo dài lên tới **3 giây hoặc hơn cho 1 frame**. Điều này giải thích tại sao người dùng chỉ thấy hiển thị 2 frame trong vòng 6 giây.
- **Giải pháp**:
  - Giảm thời gian ngủ của Client Javascript từ `1000ms` xuống **`100ms`** (hoặc thậm chí `50ms`).
  - Khi giảm xuống `100ms`, trình duyệt sẽ phát lệnh fetch tiếp theo gần như ngay lập tức sau khi nhận xong frame cũ. Nhờ đó, tốc độ hiển thị hình ảnh thực tế trên canvas sẽ đạt mức tối đa mà đường truyền mạng trường học cho phép tại thời điểm đó (không bị cộng thêm 1 giây ngủ lãng phí của client).

## Giải pháp thực hiện
- Chỉnh sửa [main.cpp](file:///D:/IOT_NDNAM/esp32_camera_yolo/main/main.cpp) để thay đổi `1000` thành `100` ở hai dòng `setTimeout(fetchFrame, 1000)` trong code Javascript của `dashboard_html`.
- Nạp lại code và kiểm tra.
