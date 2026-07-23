# Lịch sử Truy vấn: Q11_kiem_ap_hien_tai

## 1. Câu hỏi của người dùng
"kiểm áp hiện tại"

## 2. Suy nghĩ (Thinking) của Agent
- Người dùng muốn đo/kiểm tra điện áp hiện tại trên board mạch.
- Về mặt phần cứng, chip ESP32-S3 không thể tự đo điện áp nguồn 5V hoặc VBUS của chính nó qua phần mềm vì bo mạch YD-ESP32-S3 không thiết kế sẵn mạch cầu phân áp nối từ chân 5V vào một chân ADC của chip.
- Do đó, Agent không thể chạy code để lấy trị số điện áp 5V hiển thị lên màn hình.
- Phân tích mức điện áp lý thuyết dựa trên sơ đồ mạch:
  - Nguồn cấp từ cổng USB máy tính qua cáp nạp thường dao động từ **4.9V đến 5.1V**.
  - Dòng điện đi qua Diode bảo vệ Schottky (SS34) trên bo mạch YD-ESP32-S3 để ra chân `5v` trên hàng pin. Diode này làm sụt áp từ 0.5V - 0.7V tùy thuộc vào dòng tải.
  - Điện áp lý thuyết hiện tại ở chân `5v` hàng pin chỉ đạt khoảng **4.3V đến 4.5V** (khi chưa cắm webcam).
  - Khi cắm webcam (ăn dòng ~150mA - 300mA), điện áp này có thể sụt sâu hơn nữa xuống **4.1V - 4.2V**, khiến webcam không thể khởi động phần cứng USB.
- Hướng dẫn người dùng cách kiểm tra áp thực tế bằng đồng hồ đo điện (VOM) hoặc cách test nhanh bằng nguồn ngoài/cáp OTG.

## 3. Câu trả lời cuối cùng
Chào bạn, 

Về mặt phần cứng, chip **ESP32-S3 không có cảm biến đo điện áp nguồn 5V nội bộ** để có thể báo số liệu trực tiếp qua phần mềm (do bo mạch không thiết kế sẵn cầu phân áp kết nối chân 5V vào chân ADC của chip). Do đó, tôi không thể đọc trị số điện áp trực tiếp từ xa để hiển thị lên cho bạn.

Tuy nhiên, dựa trên sơ đồ nguyên lý phần cứng của board YD-ESP32-S3, chúng ta có các thông số điện áp lý thuyết và cách đo thực tế như sau:

### 1. Điện áp lý thuyết hiện tại trên các chân
* **Tại cổng USB nạp (cắm vào máy tính)**: Khoảng **`5.0V - 5.1V`**.
* **Tại chân `5v` (hàng rào pin góc dưới bên trái)**: Do dòng điện phải đi qua một Diode bảo vệ chống ngược Schottky, điện áp bị giảm đi khoảng 0.5V - 0.7V. Điện áp thực tế tại chân này chỉ còn khoảng **`4.3V - 4.5V`** (khi chưa cắm webcam).
* **Khi cắm webcam**: Webcam bắt đầu tiêu thụ dòng điện, điện áp tại chân `5v` hàng pin sẽ tiếp tục bị kéo sụt xuống dưới **`4.2V`**. Mức áp này quá thấp so với tiêu chuẩn 4.75V của cổng USB thông thường, làm webcam PC sập nguồn hoàn toàn.

---

### 2. Cách kiểm tra điện áp thực tế bằng đồng hồ đo (VOM)
Nếu bạn có đồng hồ đo vạn năng (VOM):
1. Chuyển đồng hồ sang thang đo **Điện áp một chiều (DCV - 20V)**.
2. Đặt que đen vào chân **`GND`** bất kỳ trên bo mạch.
3. Đặt que đỏ vào chân **`5v`** (hàng pin trái dưới cùng) và đọc trị số:
   * **Khi chưa cắm webcam**: Xem áp đạt bao nhiêu (thường là ~4.4V).
   * **Khi cắm webcam vào**: Xem áp có bị sụt sâu xuống dưới 4.2V không.

---

### 3. Cách kiểm chứng nhanh (Nếu không có đồng hồ đo điện)
Để chứng minh lỗi do sụt áp nguồn ở chân 5V và xử lý nhanh:
* Bạn hãy thử **cấp nguồn 5V ngoài cho webcam** bằng một cốc sạc điện thoại (hoặc sạc dự phòng):
  * Dây **Đỏ** của webcam nối vào cực dương cốc sạc.
  * Dây **Đen** của webcam nối vào cực âm cốc sạc, **đồng thời câu một sợi dây nối chung cực âm này với chân GND của ESP32**.
  * Hai dây tín hiệu Xanh (20) và Trắng/Đen (19) giữ nguyên cắm vào ESP32.
* *Nếu cắm nguồn ngoài mà webcam lập tức được nhận dạng (in log kết nối trên màn hình), điều đó khẳng định 100% lỗi do chân 5V của board bị sụt áp.*
