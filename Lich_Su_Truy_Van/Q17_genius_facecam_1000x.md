# Lịch sử Truy vấn: Q17_genius_facecam_1000x

## 1. Câu hỏi của người dùng
"cam: model Facecam 1000x"

## 2. Suy nghĩ (Thinking) của Agent
- **Phân tích thiết bị**:
  - Genius FaceCam 1000X là dòng webcam chuẩn UVC (USB Video Class) hỗ trợ độ phân giải lên đến 720p (1280x720) sử dụng chuẩn giao tiếp USB 2.0.
  - **Tương thích phần mềm**: Do là thiết bị UVC tiêu chuẩn, webcam này hoàn toàn tương thích với driver UVC Host trên ESP32-S3 (`usb_host_uvc`).
  - **Băng thông**: ESP32-S3 chỉ hỗ trợ USB Full Speed (12 Mbps). Độ phân giải cấu hình trong firmware hiện tại là 320x240 MJPEG @ 15fps, đây là cấu hình lý tưởng vì có băng thông rất thấp (khoảng ~1.5 - 2 Mbps), hoàn toàn nằm trong giới hạn truyền tải của ESP32-S3.
  - **Năng lượng tiêu thụ**: Dòng webcam HD như FaceCam 1000X yêu cầu dòng cấp từ 100mA đến 150mA khi hoạt động ổn định và có thể đạt đỉnh sụt dòng khi bắt đầu khởi tạo camera. Do đó, việc cấp nguồn cực kỳ quan trọng. Mức áp sụt 4.48V trên chân 5V của jump sẽ khiến camera bị treo hoặc không thể bật bộ dao động USB để gửi tín hiệu kết nối lên ESP32-S3.
- **Giải pháp cụ thể**:
  - Đảm bảo đấu nối dây nguồn đỏ vào chân **VBUS** (cung cấp đủ 5V trực tiếp từ máy tính/củ sạc) và dây đen vào **GND**.
  - Kiểm tra trạng thái vật lý của webcam: Dòng FaceCam 1000X có một đèn LED nhỏ màu xanh dương/xanh lá ở mặt trước. Khi được cấp nguồn thành công (đủ 5V và GND), đèn này thường sẽ sáng nhấp nháy hoặc sáng nhẹ báo hiệu mạch camera đã chạy, sau đó khi nhận diện và truyền video thành công thì đèn sẽ sáng rõ. Nếu đèn LED này hoàn toàn tối đen nghĩa là camera đang mất nguồn hoặc thiếu GND.
  - Nhắc nhở xoắn đôi dây dữ liệu Xanh (IO20) và Trắng (IO19) để chống nhiễu tín hiệu vi sai USB 12 Mbps.

## 3. Câu trả lời cuối cùng
Chào bạn, dòng webcam **Genius FaceCam 1000X** là một thiết bị UVC (USB Video Class) tiêu chuẩn, do đó nó **hoàn toàn tương thích** về mặt phần mềm với driver USB Host của ESP32-S3 đang chạy trên mạch của bạn.

Tuy nhiên, vì đây là một webcam HD (720p) nên nó có một số đặc thù phần cứng bạn cần lưu ý khi đấu nối trực tiếp:

### 1. Yêu cầu dòng điện và điện áp cấp nguồn
* Webcam FaceCam 1000X tiêu thụ dòng điện khoảng **100mA - 150mA**.
* Nếu bạn cắm dây nguồn màu đỏ vào chân **5V** trên board ESP32-S3, điện áp bị sụt qua diode bảo vệ chỉ còn **4.48V** (đúng như Dashboard hiển thị). Mức điện áp này không đủ để chip xử lý hình ảnh và cảm biến của FaceCam 1000X hoạt động, khiến camera hoàn toàn im lặng.
* **Giải pháp**: Bạn **bắt buộc phải chuyển dây Đỏ sang chân VBUS** để lấy nguồn 5V trực tiếp từ cổng USB. Chân **GND (Dây Đen)** của webcam nối vào chân **GND** trên board.

### 2. Kiểm tra đèn LED chỉ báo trên Webcam
* Mặt trước của Genius FaceCam 1000X có một **đèn LED nhỏ màu xanh**.
* Bạn hãy quan sát: Khi bạn cắm dây Đỏ vào VBUS và dây Đen vào GND, **đèn LED này có sáng hoặc nháy nhẹ lên không?**
  * **Nếu đèn LED sáng/nháy nhẹ**: Webcam đã có nguồn thành công. Lúc này nếu Dashboard vẫn báo chưa kết nối, nguyên nhân nằm ở 2 dây dữ liệu (Xanh và Trắng) đang bị nhiễu hoặc đấu ngược chân.
  * **Nếu đèn LED hoàn toàn tắt tối đen**: Webcam chưa nhận được nguồn điện hoạt động (hãy kiểm tra lại mối nối dây Đỏ và Đen).

### 3. Xử lý nhiễu 2 dây dữ liệu (Xanh lá & Trắng)
* Dây **Xanh lá (D+) nối vào IO20** và dây **Trắng (D-) nối vào IO19**.
* Đường tín hiệu USB vi sai của FaceCam 1000X chạy ở tốc độ 12 Mbps. Bạn bắt buộc phải **rút ngắn 2 dây Xanh/Trắng này xuống dưới 7cm** và **xoắn chặt chúng vào nhau** như dây thừng để triệt tiêu nhiễu điện từ. Nếu để dây jumper dài và thẳng, tín hiệu sẽ bị méo và ESP32-S3 sẽ báo lỗi nhận dạng thiết bị.
* Nếu đã xoắn dây mà đèn LED trên cam sáng nhưng Dashboard vẫn chưa nhận diện, hãy thử đổi chéo: **Xanh lá nối IO19** và **Trắng nối IO20** (đề phòng ngược dây).
