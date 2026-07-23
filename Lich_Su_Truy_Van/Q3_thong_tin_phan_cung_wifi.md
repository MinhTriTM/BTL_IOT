# Lịch sử Truy vấn: Q3_thong_tin_phan_cung_wifi

## 1. Câu hỏi của người dùng
"web cam đỏ cắm 5v, đen cắm gnd, xanh 19, đen 20. esp 32, v1128 yd esp32 23 2022 v1.3. SSID: "DThU STAFF", pass: 10012003"

## 2. Suy nghĩ (Thinking) của Agent
- Người dùng cung cấp thông tin kết nối dây phần cứng của Webcam và thông tin WiFi mới.
- Về cấu hình WiFi:
  - Cần cập nhật `WIFI_SSID` thành `"DThU STAFF"` và `WIFI_PASS` thành `"10012003"` trong tệp `main.cpp`.
  - Thực hiện thay thế bằng `replace_file_content` và biên dịch/nạp lại bằng `pio run -t upload`.
  - Quá trình nạp lại hoàn thành thành công trong 31.8 giây.
- Về đấu nối phần cứng (Webcam USB cắm trực tiếp vào ESP32-S3):
  - Bộ điều khiển USB OTG phần cứng của chip ESP32-S3 cố định: **GPIO 19 là USB D- (Data Minus)** và **GPIO 20 là USB D+ (Data Plus)**.
  - Webcam USB thông thường có 4 dây chuẩn màu: Đỏ (5V VBUS), Đen (GND), Xanh lá (D+), Trắng (D-).
  - Người dùng báo: `đỏ cắm 5v, đen cắm gnd, xanh 19, đen 20` (có thể người dùng bị nhầm màu dây trắng thành đen, hoặc cáp của họ có 2 dây đen).
  - Phân tích đấu nối của người dùng:
    - Dây xanh (D+) đang cắm vào chân 19 (D-).
    - Dây đen/trắng (D-) đang cắm vào chân 20 (D+).
    - **Vấn đề**: Người dùng đang bị **ĐẤU NGƯỢC** hai dây tín hiệu D+ và D-. Khi đấu ngược, ESP32-S3 sẽ không thể nhận dạng thiết bị USB và sinh lỗi `USB_HOST` liên tục.
  - Giải pháp: Khuyên người dùng đổi ngược lại vị trí hai chân này (Dây xanh cắm chân 20, dây đen/trắng dữ liệu cắm chân 19).

## 3. Câu trả lời cuối cùng
Chào bạn, tôi đã cập nhật thông tin WiFi mới và nạp lại code thành công! Dưới đây là báo cáo chi tiết và một lưu ý cực kỳ quan trọng về cách bạn đấu dây webcam:

### 1. Cập nhật và Nạp thành công WiFi mới
* **SSID mới**: `"DThU STAFF"`
* **Password**: `"10012003"`
* **Trạng thái nạp**: Biên dịch lại `main.cpp` và nạp thành công xuống ESP32-S3 qua cổng `COM13` (mất 31.8 giây). Thiết bị đã reset và đang tìm kết nối WiFi `"DThU STAFF"`.

### 2. ⚠️ LƯU Ý QUAN TRỌNG: Cảnh báo đấu ngược dây tín hiệu Webcam
Dựa trên thông tin đấu nối của bạn: `xanh 19, đen 20`, bạn đang có khả năng bị **đấu ngược dây tín hiệu USB**:

* **Nguyên lý USB OTG phần cứng trên ESP32-S3**:
  * **GPIO 19** bắt buộc phải là chân **USB D-** (Data Minus).
  * **GPIO 20** bắt buộc phải là chân **USB D+** (Data Plus).
* **Màu dây USB chuẩn của Webcam**:
  * Đỏ: nguồn 5V (Bạn đấu 5V là đúng).
  * Đen: GND (Bạn đấu GND là đúng).
  * **Xanh lá (Green)**: tín hiệu **D+** (Bạn đang đấu vào GPIO 19 -> **Bị ngược**).
  * **Trắng** (hoặc đen dữ liệu): tín hiệu **D-** (Bạn đang đấu vào GPIO 20 -> **Bị ngược**).

👉 **Cách khắc phục**:
Bạn cần đảo ngược lại hai dây tín hiệu này:
* Đấu **dây Xanh (D+) vào GPIO 20**.
* Đấu **dây dữ liệu còn lại (D-) vào GPIO 19**.

Nếu không đảo lại, chip ESP32-S3 sẽ không nhận diện được webcam và trong log giám sát serial sẽ in ra lỗi liên tục.
