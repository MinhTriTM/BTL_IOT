# Truy vấn Q90: Mã hóa YUY2 sang JPEG trên ESP32-S3 để loại bỏ nghẽn mạng TCP

## Câu hỏi của người dùng
"vẫn quá delay, esp ko thể xử lý nỗi"

## Suy nghĩ (Thinking) của Agent
- **Phân tích nguyên nhân sâu xa**:
  - Dữ liệu ảnh thô `160x120 YUY2` nặng tới **38.4 KB** per frame.
  - Mặc dù ESP32-S3 xử lý nhàn nhã, nhưng việc truyền 38.4KB dữ liệu thô liên tục qua sóng WiFi trường học bị nghẽn sẽ gây ra hiện tượng nghẽn hàng đợi TCP gửi (TCP Tx Buffer) trong stack lwIP của ESP-IDF. Lệnh gửi dữ liệu HTTP sẽ bị block hàng giây để đợi ACK từ Client.
  - Kết quả là tốc độ truyền bị chậm lại chỉ còn 1 frame sau mỗi vài giây (delay rất lớn).
- **Giải pháp triệt để**:
  - Bắt buộc phải **nén YUY2 sang JPEG** trực tiếp trên ESP32-S3 trước khi gửi. Một tấm ảnh JPEG 160x120 chỉ nặng khoảng **3KB** (nhỏ hơn 12 lần so với 38KB YUY2 thô!).
  - Băng thông giảm 12 lần sẽ giúp truyền tải qua WiFi trường học tức thời, không bao giờ bị nghẽn TCP. Giao diện Dashboard sẽ nhận JPEG trực tiếp qua luồng `/stream` truyền thống vô cùng mượt mà.
- **Cách thực hiện nén YUY2 -> JPEG trên ESP32-S3**:
  - Sử dụng thư viện nén JPEG phần mềm của ESP-IDF (như component `esp_jpeg` chính thức từ Espressif).
  - Ta cần kiểm tra xem thư mục dự án có cấu hình dependency cho `esp_jpeg` chưa, hoặc ta có thể thêm nó vào `main/idf_component.yml` để PlatformIO tự động tải về khi biên dịch.

## Giải pháp thực hiện
- Kiểm tra danh sách tệp tin trong thư mục `main` để tìm `idf_component.yml`.
- Nếu chưa có, ta sẽ tạo tệp `main/idf_component.yml` khai báo dependency `espressif/esp_jpeg`.
