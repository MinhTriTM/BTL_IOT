# KH2: QUY TRÌNH AI MÔN IoT - NHẬN DẠNG & ĐẾM SỐ LƯỢNG NẤM BÀO NGƯ
*(Trọng tâm: Phục vụ mô hình AI đếm nấm cho Bài tập lớn - Phần NCKH nhận dạng bệnh kèm theo)*

---

## 1. MỤC TIÊU AI TRONG BÀI TẬP LỚN MÔN IoT
* **Nhiệm vụ:** Nhận diện vị trí tai nấm bào ngư trên ảnh và đếm chính xác số lượng nấm hiển thị trên khung hình camera thời gian thực.
* **Mô hình lựa chọn:** **YOLOv8-Nano (YOLOv8n)**. Đây là phiên bản mô hình nhẹ nhất (khoảng 3.2 triệu tham số, dung lượng file ~6MB), tối ưu nhất để triển khai chạy suy luận tốc độ cao trên thiết bị nhúng tại biên NVIDIA Jetson Nano.
* **Định dạng dữ liệu:** Nhãn duy nhất: `mushroom`.

---

## 2. QUY TRÌNH XÂY DỰNG DATASET & TRAINING CHO MÔN IoT

Do hiện tại nhóm **chưa có mô hình YOLO nào** và **chưa được huấn luyện**, chúng ta áp dụng quy trình thu thập dữ liệu và huấn luyện nhanh gọn phù hợp với tiến độ Bài tập lớn:

```
[Tải Dataset nấm có sẵn trên Roboflow] (~1000 ảnh gán nhãn)
                  │
                  ▼
[Chụp thêm 100-200 ảnh nấm thực tế tại trại] (Bằng Webcam qua Jetson Nano)
                  │
                  ▼
[Gán nhãn lớp 'mushroom' trên Roboflow]
                  │
                  ▼
[Huấn luyện YOLOv8n trên Google Colab] (Chạy GPU miễn phí, 50-80 epochs)
                  │
                  ▼
[Tải file best.pt về Jetson Nano] ──▶ Convert sang TensorRT .engine
```

### Chi tiết các bước thực hiện:
1. **Bước 1: Thu thập Dataset nền tảng (Tải mẫu sẵn)**
   * Truy cập Roboflow Universe tìm kiếm các bộ dữ liệu đã được gán nhãn sẵn về nấm bào ngư (`oyster mushroom detection`).
   * Tải về khoảng 1000 ảnh nấm đã gán nhãn chuẩn định dạng YOLOv8 để làm tập dữ liệu huấn luyện ban đầu.
2. **Bước 2: Thu thập ảnh thực tế bổ sung**
   * Đặt Webcam USB trước kệ nấm thực tế, chụp khoảng 100–200 tấm ảnh nấm bào ngư ở các góc độ và điều kiện ánh sáng khác nhau (bật/tắt đèn LED trợ sáng) để mô hình thích nghi tốt với môi trường thực tế của bạn.
3. **Bước 3: Gán nhãn dữ liệu (Data Annotation)**
   * Đẩy 200 ảnh thực tế lên dự án Roboflow.
   * Tiến hành vẽ khung Bounding Box ôm sát tất cả các tai nấm xuất hiện trong ảnh và đặt duy nhất một nhãn tên là `mushroom`.
4. **Bước 4: Huấn luyện mô hình (Training)**
   * Tạo một file Jupyter Notebook chạy trên Google Colab (sử dụng GPU T4 miễn phí).
   * Cài đặt thư viện: `pip install ultralytics`
   * Viết code huấn luyện ngắn gọn:
     ```python
     from ultralytics import YOLO
     # Tải model pre-trained YOLOv8n
     model = YOLO("yolov8n.pt") 
     # Huấn luyện mô hình với dataset của bạn
     model.train(data="dataset_config.yaml", epochs=80, imgsz=640, device=0)
     ```
   * Thời gian huấn luyện dự kiến: Khoảng 30 - 45 phút trên Colab. Tải file `best.pt` sau khi train xong về máy.
5. **Bước 5: Tối ưu hóa TensorRT trên Jetson Nano**
   * Chuyển đổi file `best.pt` sang định dạng ONNX.
   * Trên Jetson Nano, sử dụng bộ công cụ TensorRT biên dịch ONNX thành file `.engine` để kích hoạt tăng tốc phần cứng GPU CUDA. 
   * Hiệu năng: Đạt tốc độ suy luận **25 - 30 FPS** cực kỳ mượt mà.

---

## 3. ĐỊNH HƯỚNG NÂNG CẤP NCKH SAU NÀY (KÈM THEO)
*(Ưu tiên định hướng nghiên cứu: Đoàn Minh Trí)*

Sau khi hoàn thành Bài tập lớn, mô hình AI sẽ được Đoàn Minh Trí định hướng nâng cấp lên nghiên cứu khoa học chuyên sâu:
* **Mở rộng Đề tài 1 (Đo lường sinh trưởng):** Huấn luyện mô hình YOLOv8 phát hiện thêm nhãn `calibration_tag` (decal đỏ hiệu chuẩn) và viết thuật toán Python đo đường kính tai nấm thực tế (mm), tự động gán nhãn trạng thái sinh trưởng: Non, Lớn, Già.
* **Mở rộng Đề tài 2 (Nhận diện bệnh nấm - Phan Trần Gia Hưng):** Hưng sẽ kế thừa hạ tầng AI này để gắn nhãn bổ sung và huấn luyện mô hình YOLOv8 Multi-class phân loại 5 loại bệnh nấm (trắng, xanh, đen, xám, khô) nhằm đưa ra cảnh báo sớm bệnh dịch lây lan.
