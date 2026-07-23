# Lịch sử Truy vấn: Q5_chua_ket_noi_webcam

## 1. Câu hỏi của người dùng
"Chưa Kết Nối Webcam
Vui lòng cắm webcam USB vào cổng USB OTG của board ESP32-S3.
Sau đó nhấn nút dưới đây để tải lại luồng video."

## 2. Suy nghĩ (Thinking) của Agent
- Người dùng nhận được trang HTML báo lỗi `"Chưa Kết Nối Webcam"`. Trang web này do chính ESP32-S3 phản hồi, chứng tỏ ESP32-S3 đã kết nối WiFi thành công và chạy Web Server bình thường.
- Đã thực hiện đọc log Serial trực tiếp qua cổng `COM13` và phát hiện:
  - Log dừng lại ở: `I (2608) UVC_CAM: System ready. Waiting for webcam connection...`
  - Hoàn toàn không phát sinh sự kiện kết nối thiết bị USB (`UVC_HOST_DRIVER_EVENT_DEVICE_CONNECTED`).
- Khẳng định: Board ESP32-S3 chưa nhận biết được sự hiện diện của Webcam ở mức vật lý.
- Nguyên nhân chính:
  1. Chưa đảo lại vị trí chân dữ liệu D+ và D- (Xanh lá cắm GPIO 20, Trắng/đen dữ liệu cắm GPIO 19).
  2. Dây đấu nối lỏng lẻo hoặc tiếp xúc kém trên hàng rào pin.
  3. Webcam bị sụt áp nguồn 5V/GND hoặc Webcam không được cấp nguồn đầy đủ.
- Giải pháp: Đưa ra quy trình kiểm tra phần cứng 4 bước rõ ràng để người dùng xử lý.

## 3. Câu trả lời cuối cùng
Chào bạn, việc trang web hiển thị thông báo lỗi này chứng tỏ **ESP32-S3 của bạn đã hoạt động rất tốt**: chip đã kết nối WiFi thành công, chạy Web Server và bạn đã truy cập được vào địa chỉ IP của nó.

Tuy nhiên, log hệ thống từ cổng Serial báo rằng **ESP32-S3 vẫn chưa nhận diện thấy bất kỳ kết nối USB nào ở chân GPIO 19 và 20** (log dừng lại ở dòng `Waiting for webcam connection...`).

Bạn vui lòng kiểm tra kỹ phần cứng theo 4 bước sau để giải quyết:

### Bước 1: Kiểm tra việc đảo dây D+ và D- (Khả năng cao nhất)
Hãy đảm bảo bạn đã đảo dây dữ liệu đúng như sau:
* **Dây Xanh lá (D+)** của webcam: Phải cắm vào chân **GPIO 20** (IO20).
* **Dây Trắng** (hoặc dây dữ liệu thứ tư - **D-**) của webcam: Phải cắm vào chân **GPIO 19** (IO19).
*(Nếu bạn vẫn đang cắm Xanh vào 19 và Trắng/Đen vào 20 thì chip sẽ không bao giờ nhận diện được).*

### Bước 2: Kiểm tra tiếp xúc của dây cắm
Đấu nối trực tiếp bằng tay vào hàng rào pin của board rất dễ bị lỏng:
* Hãy tắt nguồn board ESP32-S3 trước.
* Rút ra và cắm lại thật chặt các dây dữ liệu trên chân **IO19** và **IO20**.
* Đảm bảo các mối nối dây đồng (nếu có) được quấn chặt và không bị chạm vào nhau gây chập mạch tín hiệu.

### Bước 3: Kiểm tra nguồn điện cấp cho Webcam
* Webcam USB cần dòng điện khá lớn để khởi động cảm biến ảnh.
* Đảm bảo **dây Đỏ** (5V) và **dây Đen** (GND) của Webcam được cắm chắc chắn vào chân **5V** và chân **GND** của board ESP32.
* Nếu Webcam của bạn có đèn LED chỉ thị nguồn, hãy kiểm tra xem đèn LED của Webcam có sáng lên khi bạn cấp nguồn cho ESP32 hay không.

### Bước 4: Khởi động lại
Sau khi đã kiểm tra chắc chắn các bước trên:
1. Hãy cắm Webcam vào board ESP32-S3.
2. Cấp nguồn cho ESP32-S3.
3. Nhấn nút **Tải lại trang** trên trình duyệt điện thoại/máy tính của bạn để cập nhật luồng video.
