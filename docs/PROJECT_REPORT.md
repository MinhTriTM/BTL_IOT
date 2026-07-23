# 📘 BÁO CÁO DỰ ÁN (PROJECT REPORT)
## HỆ THỐNG IOT GIÁM SÁT & CẢNH BÁO VI KHÍ HẬU NHÀ NẤM VÂN CHI ĐỎ

---

### 📋 1. TỔNG QUAN DỰ ÁN
- **Tên dự án**: Hệ thống Quan trắc Vi khí hậu & Tự chẩn đoán sự cố cho Nhà Nấm Vân Chi Đỏ ứng dụng IoT Multi-Node.
- **Mã đề tài / Học phần**: Báo Cáo Bài Tập Lớn Học Phần Internet of Things (IoT).
- **Tác giả / Sinh viên thực hiện**: Nguyễn Đình Nam.
- **Giảng viên hướng dẫn**: TS. Tương / ThS. Văn Chí Đỏ.
- **Nền tảng vi điều khiển**: ESP32-S3-DevKitC-1 N8R2 (Dual Type-C) & ESP8266 NodeMCU CH340.
- **Nền tảng Cloud**: Firebase Realtime Database (HTTPS REST API) + Blynk IoT Cloud.

---

### 🎯 2. MỤC TIÊU ĐỀ TÀI
1. **Giám sát thời gian thực (Real-time Monitoring)**: Đo lường 4 chỉ số vi khí hậu cốt lõi trong nhà nuôi trồng nấm Vân Chi Đỏ:
   - Nhiệt độ không khí (°C) từ cảm biến **DHT11**.
   - Độ ẩm tương đối (%RH) từ cảm biến **DHT11**.
   - Nồng độ khí CO2 / Chất lượng không khí (ppm) từ cảm biến **MQ-135**.
   - Cường độ ánh sáng (Lux) từ cảm biến **BH1750 (I2C Bus)**.
2. **Hệ thống điều khiển & Cảnh báo 5 cấp độ (5-LED Console)**:
   - Tự động / Thủ công điều khiển 5 đèn LED trạng thái tương ứng với 5 chân GPIO (15, 16, 17, 18, 19).
3. **Hệ thống Tự chẩn đoán sự cố qua đèn LED RGB (Neopixel GPIO 48)**:
   - Phát hiện và báo mã nhấp nháy Đỏ cho từng lỗi: sai chân cắm, thiếu cảm biến DHT11/BH1750/MQ-135, mất kết nối Wi-Fi/Firebase/MQTT.
4. **Ứng dụng Giám sát Đa nền tảng**:
   - Web Dashboard HSL Futuristic Responsive & Mobile App (PWA) xem trực tiếp từ xa trên điện thoại và máy tính.

---

### 🏗️ 3. KẾT QUẢ TRIỂN KHAI VẬT LÝ & PHẦN MỀM

| Hạng mục | Trạng thái | Ghi chú |
| :--- | :---: | :--- |
| **Phần cứng ESP32-S3** | ✅ HOÀN THÀNH | Đã đi dây 3 cảm biến + 5 LED + Neopixel RGB GPIO 48 |
| **Phần cứng ESP8266** | ✅ HOÀN THÀNH | Đã nạp code Node dự phòng, Captive Portal Wi-Fi |
| **Mã chẩn đoán LED RGB** | ✅ HOÀN THÀNH | 8 Mã hiệu ứng màu sắc & số lần nhấp nháy báo lỗi |
| **Firebase Web Dashboard** | ✅ HOÀN THÀNH | Chạy mượt mạị trên `index.html` |
| **Mobile App (PWA)** | ✅ HOÀN THÀNH | Hỗ trợ cài đặt trên iPhone & Android |
| **Kho mã nguồn GitHub** | ✅ HOÀN THÀNH | Đẩy lên https://github.com/MinhTriTM/BTL_IOT.git |

---

### 📈 4. ĐÁNH GIÁ & HUỚNG MỞ RỘNG
- **Ưu điểm**:
  - Tốc độ đáp ứng thời gian thực dưới **300ms**.
  - Tính năng tự chẩn đoán bằng LED Neopixel RGB độc đáo, giúp phát hiện sự cố cắm sai dây ngay lập tức mà không cần máy tính.
  - Dự phòng 2 tầng (ESP32-S3 Master + ESP8266 Backup).
- **Hướng phát triển tiếp theo**:
  - Tích hợp mô hình AI / Deep Learning nhận diện bệnh nấm qua ESP32-CAM / Webcam.
  - Tích hợp thêm cảm biến độ ẩm đất và van điện từ tự động tưới phun sương.
