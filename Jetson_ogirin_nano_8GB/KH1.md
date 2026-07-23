# KH1: KẾ HOẠCH BÀI TẬP LỚN MÔN IoT - HỆ THỐNG GIÁM SÁT NHÀ NẤM THÔNG MINH
*(Trọng tâm: Hoàn thành Bài tập lớn môn IoT hiện tại - Phần NCKH kèm theo định hướng tương lai)*

---

## 1. MỤC TIÊU BÀI TẬP LỚN MÔN IoT
1. **Giám sát môi trường:** Thu thập dữ liệu nhiệt độ, độ ẩm không khí và độ ẩm phôi nấm thời gian thực.
2. **Truyền luồng hình ảnh:** Stream video chất lượng cao từ Webcam giám sát kệ nấm bào ngư về bộ xử lý trung tâm.
3. **Nhận diện và đếm số lượng nấm (AI Edge):** Tích hợp mô hình học sâu YOLOv8-Nano trên máy tính nhúng NVIDIA Jetson Nano để tự động khoanh vùng và đếm số lượng tai nấm bào ngư.
4. **Giao diện giám sát (Dashboard):** Hiển thị các đồ thị cảm biến thời gian thực và khung hình camera đã được vẽ bounding box nhận diện nấm lên một giao diện Web.

---

## 2. KIẾN TRÚC HỆ THỐNG MÔN IoT (THỰC TẾ & KHẢ THI)

Hệ thống được thiết kế tối ưu, khắc phục hoàn toàn giới hạn băng thông USB của ESP32-S3 bằng cách phân chia nhiệm vụ rõ ràng:

```
                  ┌────────────────────────────────────────┐
                  │          USB Webcam HD (720p)          │
                  └──────────────────┬─────────────────────┘
                                     │ (Kết nối USB 3.0 trực tiếp)
                                     ▼
┌──────────────┐  (Dữ liệu cảm biến) ┌────────────────────────────────────────┐
│ YD-ESP32-S3  ├───────────────────▶│         NVIDIA Jetson Nano 8GB         │
│ (WiFi Node)  │   Giao thức MQTT   │ - Kéo camera qua OpenCV                │
└──────────────┘                    │ - Chạy YOLOv8n đếm nấm (CUDA GPU)      │
                                    │ - Chạy MQTT Broker & Web Dashboard     │
                                    └──────────────────┬─────────────────────┘
                                                       │
                                                       ▼
                                            Giao diện Web Dashboard
```

* **Node đầu cuối (YD-ESP32-S3):** Chỉ làm nhiệm vụ đọc cảm biến môi trường (hoặc chạy code giả lập dữ liệu) và gửi lên MQTT Broker qua mạng Wi-Fi LAN cục bộ.
* **Bộ xử lý trung tâm (NVIDIA Jetson Nano 8GB):**
  * Cắm trực tiếp USB Webcam vào cổng USB 3.0 của Jetson Nano để thu nhận hình ảnh mượt mà (720p @ 15 FPS) mà không tốn tài nguyên truyền tải của ESP32.
  * Chạy mô hình YOLOv8n tăng tốc đồ họa CUDA GPU để nhận diện và đếm số lượng nấm.
  * Chạy MQTT Broker (Mosquitto) và Hosting Web Dashboard để hiển thị toàn bộ hệ thống.

---

## 3. TIẾN ĐỘ THỰC HIỆN BÀI TẬP LỚN MÔN IoT (HỌC KỲ HIỆN TẠI)

* **Tuần 1: Thiết lập phần cứng & Kết nối cơ bản**
  * Cắm USB Webcam vào Jetson Nano, kiểm tra luồng OpenCV bằng Python.
  * Khởi động MQTT Broker trên Jetson Nano. Nạp code cho ESP32-S3 gửi dữ liệu cảm biến (theo 1 trong 3 phương án ở KH3) lên Jetson Nano qua MQTT.
* **Tuần 2: Xây dựng và tích hợp mô hình AI đếm nấm**
  * Gom dữ liệu mở và huấn luyện nhanh mô hình YOLOv8n đếm nấm (nhãn duy nhất `mushroom`) trên Google Colab.
  * Chuyển đổi mô hình sang TensorRT chạy trực tiếp trên Jetson Nano để đạt tốc độ 25 - 30 FPS.
* **Tuần 3: Xây dựng Dashboard & Hoàn thiện báo cáo**
  * Thiết kế giao diện Web Dashboard hiển thị các biểu đồ nhiệt, ẩm thời gian thực và ô stream video đã vẽ khung AI nhận diện nấm.
  * Kiểm thử toàn bộ hệ thống chạy liên tục, quay video demo và hoàn thiện quyển báo cáo Bài tập lớn môn IoT để nộp.

---

## 4. ĐỊNH HƯỚNG TÁI TẬN DỤNG CHO NCKH SAU NÀY (KÈM THEO)
*(Ưu tiên định hướng nghiên cứu: Đoàn Minh Trí)*

Sau khi hoàn thành Bài tập lớn môn IoT, hệ thống phần cứng và luồng truyền thông sẽ được giữ nguyên để nâng cấp làm đề tài NCKH cấp Trường/Tỉnh dưới sự điều phối ưu tiên của **Đoàn Minh Trí**:
* **Nâng cấp AI đo sinh trưởng:** Thay vì chỉ đếm nấm cơ bản, nâng cấp thuật toán phát hiện và đo đường kính tai nấm (quy đổi mm từ decal đỏ hiệu chuẩn), phân loại 3 giai đoạn Non, Lớn, Già.
* **Xây dựng mô hình dự báo sản lượng:** Thu thập dữ liệu tăng trưởng của 100 phôi nấm qua 2 vụ nấm thực tế, kết hợp dữ liệu môi trường tích lũy để huấn luyện mô hình dự báo khối lượng và ngày thu hoạch.
