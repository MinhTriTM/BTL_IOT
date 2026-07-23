# KH3: THIẾT KẾ PHẦN CỨNG & HIỆN THỰC HÓA 3 PHƯƠNG ÁN DỮ LIỆU CẢM BIẾN MÔN IoT
*(Trọng tâm: Hiện thực phần cứng và cảm biến cho Bài tập lớn - Phần NCKH Slider nâng cao kèm theo)*

---

## 1. HIỆN THỰC HÓA 3 PHƯƠNG ÁN DỮ LIỆU CẢM BIẾN CHO BÀI TẬP LỚN

Nhà nấm chính thức của bạn đã hoạt động ổn định và đẩy dữ liệu lên Blynk Cloud. Chúng ta hiện thực 3 phương án để lấy dữ liệu phục vụ Bài tập lớn môn IoT:

### Phương án 1: Kéo dữ liệu từ Blynk Cloud của nhà nấm hiện tại về (Khuyên dùng vì nhanh nhất)
* **Cách thực hiện:** Jetson Nano chạy file script Python [blynk_pull.py](file:///D:/IOT_NDNAM/blynk_pull.py) đã được tạo sẵn ở thư mục gốc. Script này gửi HTTP GET request định kỳ lên Blynk REST API để lấy các giá trị Virtual Pin của nhà nấm thật và lưu vào SQLite Database cục bộ trên Jetson Nano.
* **Đấu nối:** Không cần kết nối phần cứng cảm biến gì thêm, không tốn chi phí linh kiện. Chỉ cần Jetson Nano kết nối Internet mạng trường/nhà.

### Phương án 2: Giả lập dữ liệu cảm biến qua ESP32/ESP8266 (Khuyên dùng để mang đi báo cáo trên lớp)
* **Cách thực hiện:** Bạn nạp file [esp_mqtt_simulator.ino](file:///D:/IOT_NDNAM/esp_mqtt_simulator.ino) đã tạo ở thư mục gốc vào board ESP32-S3 hoặc ESP8266. Board ESP kết nối Wi-Fi và gửi dữ liệu nhiệt ẩm giả lập biến thiên theo chu kỳ sinh học của nấm lên địa chỉ IP của Jetson Nano qua giao thức MQTT sau mỗi 10 giây.
* **Đấu nối:** Chỉ cần cắm cáp USB cấp nguồn cho ESP32-S3/ESP8266 từ máy tính, không cần gắn cảm biến vật lý. Jetson Nano chạy MQTT Broker (Mosquitto) để nhận dữ liệu.

### Phương án 3: Mua mới cảm biến, làm mới hệ thống 100% (Dự phòng lâu dài)
* **Cách thực hiện:** Kết nối cảm biến nhiệt ẩm không khí công nghiệp **SHT30-F** (giao tiếp I2C) và cảm biến độ ẩm phôi nấm loại điện dung (giao tiếp ADC) trực tiếp vào board YD-ESP32-S3. Lập trình ESP32-S3 đọc dữ liệu thực tế và gửi về Jetson Nano qua MQTT.
* **Sơ đồ đấu nối:**
  * Cảm biến SHT30-F: chân VCC -> 3.3V, GND -> GND, SDA -> GPIO41, SCL -> GPIO42 của YD-ESP32-S3.
  * Cảm biến độ ẩm phôi: chân VCC -> 3.3V, GND -> GND, AOUT -> GPIO1 (ADC) của YD-ESP32-S3.

---

## 2. KẾT NỐI PHẦN CỨNG SẴN CÓ CHO BÀI TẬP LỚN MÔN IoT

Chúng ta tận dụng các linh kiện bạn đang có để thiết lập hệ thống cảnh báo và bổ trợ hình ảnh:

1. **Đèn LED trợ sáng:**
   * Lắp đặt dải LED hướng trực tiếp vào kệ nấm. 
   * ESP32-S3 điều khiển một module Relay 5V Opto. Khi Jetson Nano chuẩn bị chụp ảnh/quay video, ESP32 bật Relay cấp nguồn 12V cho LED sáng lên làm "đèn flash" trợ sáng giúp ảnh sắc nét, sau đó tắt đi để tiết kiệm điện.
2. **Mạch loa Bluetooth & Loa 15W:**
   * Kết nối loa 15W vào mạch Bluetooth. Cấp nguồn nuôi mạch Bluetooth từ nguồn 12V tổng (hạ áp nếu mạch yêu cầu 5V).
   * Jetson Nano kết nối Bluetooth với loa. Khi chương trình Python chạy AI phát hiện số lượng nấm thay đổi đột ngột hoặc có lỗi hệ thống, Jetson Nano sẽ phát file âm thanh còi hú báo động ra loa.
3. **Nguồn điện:**
   * Sử dụng 01 **Nguồn tổ ong 12V-5A** làm nguồn tổng để cấp cho dải LED, mạch loa Bluetooth.
   * Sử dụng 01 **Mạch hạ áp DC-DC Buck XL4015 (5A)** hạ áp từ 12V xuống 5V-3A ổn định cấp nguồn cho NVIDIA Jetson Nano và board YD-ESP32-S3.

---

## 3. DANH MỤC MUA SẮM LINH KIỆN CHO BÀI TẬP LỚN MÔN IoT

Dưới đây là danh mục linh kiện cần mua thêm để hoàn thành hệ thống BTL môn IoT:

| STT | Tên linh kiện | Mục đích sử dụng | Số lượng | Giá ước tính |
| :---: | :--- | :--- | :---: | :---: |
| 1 | Nguồn tổ ong 12V-5A | Nguồn tổng nuôi toàn hệ thống LED, Loa, Motor. | 1 cái | 120,000đ |
| 2 | Mạch hạ áp Buck XL4015 (5A) | Hạ áp 12V xuống 5V-3A ổn định nuôi Jetson Nano. | 1 cái | 45,000đ |
| 3 | Mạch Relay Opto 5V | Cho ESP32-S3 đóng ngắt nguồn đèn LED. | 1 cái | 20,000đ |
| 4 | Cáp USB mở rộng có lọc nhiễu 3m | Kết nối Webcam từ kệ nấm về cổng USB Jetson Nano. | 1 sợi | 80,000đ |
| | **TỔNG CHI PHÍ MUA SẮM BTL (Phương án Blynk/Giả lập)** | | | **~265,000đ** |
| 5 | Cảm biến nhiệt ẩm SHT30-F | Đo nhiệt ẩm không khí (chống nước/chống ẩm vỏ kim loại). | 1 cái | 110,000đ |
| 6 | Cảm biến độ ẩm phôi nấm | Loại điện dung v2.0 chống ăn mòn. | 1 cái | 35,000đ |
| | **TỔNG CHI PHÍ MUA SẮM BTL (Có cảm biến mới 100%)** | | | **~410,000đ** |

---

## 4. ĐỊNH HƯỚNG TÁI TẬN DỤNG CHO NCKH SAU NÀY (KÈM THEO)
*(Ưu tiên định hướng nghiên cứu: Đoàn Minh Trí)*

Sau khi hoàn thành môn học, cơ cấu phần cứng sẽ được Đoàn Minh Trí định hướng nâng cấp lên hệ thống NCKH quét tự động quy mô lớn:
* **Lắp đặt cơ cấu Slider nhôm quét camera:** Sử dụng thanh nhôm định hình 2020 dài 2m, cụm con trượt V-slot, dây đai GT2 và **động cơ bước (Step Motor) kèm khung nhôm** sẵn có để làm ray trượt camera tự động. ESP32-S3 sẽ điều khiển driver động cơ bước (TMC2209/A4988) và đọc 2 công tắc hành trình để di chuyển cụm camera quét 100 phôi nấm tuần tự.
* **Nâng cấp cảm biến:** Triển khai cảm biến công nghiệp SHT30-F trên diện rộng và đồng bộ dữ liệu sâu hơn.
