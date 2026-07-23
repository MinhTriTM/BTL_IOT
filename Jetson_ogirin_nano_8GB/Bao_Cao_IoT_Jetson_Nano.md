# BÁO CÁO BÀI TẬP LỚN MÔN INTERNET OF THINGS (IoT)
## ĐỀ TÀI: HỆ THỐNG TRUYỀN HÌNH ẢNH KHÔNG DÂY TẠI BIÊN DỰA TRÊN THIẾT BỊ ĐẦU CUỐI YD-ESP32-S3 UVC CAMERA VÀ MÁY TÍNH NHÚNG NVIDIA JETSON NANO

---

## 1. GIỚI THIỆU ĐỀ TÀI
### 1.1. Đặt vấn đề
Trong các hệ thống giám sát an ninh hoặc nông nghiệp thông minh hiện nay, việc truyền tải dữ liệu video chất lượng cao từ camera về máy chủ đám mây (Cloud Server) thường gặp các rào cản lớn về:
* **Băng thông:** Video thô chiếm dụng lượng băng thông mạng rất lớn.
* **Độ trễ:** Việc truyền tải qua Internet làm tăng thời gian phản hồi, không đáp ứng được yêu cầu thời gian thực.
* **Chi phí:** Phí duy trì máy chủ đám mây và đường truyền băng thông rộng.

Để giải quyết vấn đề này, xu hướng **Edge Computing (Tính toán tại biên)** kết hợp với **Edge AI** ra đời. Bằng cách thực hiện xử lý dữ liệu và chạy các mô hình trí tuệ nhân tạo ngay tại thiết bị biên (Edge Server) trong mạng cục bộ, hệ thống có thể tối ưu hóa độ trễ xuống mức mili-giây, giảm tải băng thông internet và tăng tính độc lập bảo mật.

### 1.2. Giải pháp thực hiện trong Bài tập lớn
Đồ án xây dựng một hệ thống IoT hoàn chỉnh thu nhỏ bao gồm hai thành phần chính:
1. **Node đầu cuối (Edge Node):** Sử dụng bo mạch vi điều khiển **YD-ESP32-S3-N16R8** kết hợp với **USB Webcam** chuẩn UVC. Board nhúng này đóng vai trò thu nhận hình ảnh thô từ camera, chuyển đổi định dạng và phát luồng video (HTTP MJPEG Stream) qua mạng Wi-Fi cục bộ.
2. **Bộ xử lý biên (Edge Server/Gateway):** Sử dụng máy tính nhúng **NVIDIA Jetson Nano 8GB**. Jetson Nano kéo luồng video qua giao thức HTTP từ ESP32-S3, đưa vào mô hình học sâu **YOLOv8** để nhận diện đối tượng thời gian thực và hiển thị kết quả giám sát.

---

## 2. KIẾN TRÚC HỆ THỐNG
Hệ thống được thiết kế theo kiến trúc 3 lớp tiêu chuẩn của một ứng dụng IoT:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                       SƠ ĐỒ KIẾN TRÚC HỆ THỐNG                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  [ Lớp Thiết Bị ]                                                        │
│  ┌─────────────────┐             ┌─────────────────┐                    │
│  │   USB Webcam    ├────────────►│  YD-ESP32-S3    │                    │
│  │ (Genius 1000X)  │  USB YUY2   │  (UVC Host)     │                    │
│  └─────────────────┘             └────────┬────────┘                    │
│                                           │                             │
│                                           │ (HTTP MJPEG Stream)         │
│  [ Lớp Mạng ]                             ▼                             │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                    Mạng Wi-Fi Cục Bộ (LAN)                        │  │
│  └────────────────────────────────┬──────────────────────────────────┘  │
│                                   │                                     │
│                                   ▼                                     │
│  [ Lớp Ứng Dụng ]                                                       │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                       NVIDIA Jetson Nano 8GB                      │  │
│  │  ┌──────────────────────┐             ┌────────────────────────┐  │  │
│  │  │ OpenCV VideoCapture  ├────────────►│ YOLOv8 Inference Engine│  │  │
│  │  │ (Đọc luồng stream)   │  Raw Frame  │ (CUDA GPU Acceleration)│  │  │
│  │  └──────────────────────┘             └──────────┬─────────────┘  │  │
│  │                                                  │                │  │
│  │                                                  ▼                │  │
│  │                                           Màn hình hiển thị       │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

* **Lớp Thiết bị (Perception Layer):** Chịu trách nhiệm chụp ảnh thực tế thông qua Webcam và xử lý ban đầu (chuyển đổi từ không gian màu YUY2 sang RGB và nén sang JPEG) trên chip ESP32-S3.
* **Lớp Mạng (Network Layer):** Sử dụng giao thức Wi-Fi (chuẩn 802.11 b/g/n) truyền luồng dữ liệu MJPEG từ HTTP Server của ESP32-S3 tới Client.
* **Lớp Ứng dụng/Xử lý (Application & Processing Layer):** Máy tính biên Jetson Nano đóng vai trò nhận diện, phân tích hình ảnh và đưa ra cảnh báo thời gian thực.

---

## 3. THIẾT KẾ PHẦN CỨNG
Hệ thống sử dụng các linh kiện phần cứng thực tế sau:

1. **Bo mạch YD-ESP32-S3-N16R8:** 
   * Vi điều khiển lõi kép Xtensa LX7 32-bit chạy ở xung nhịp 240MHz.
   * Bộ nhớ: 16MB Flash và 8MB PSRAM (bắt buộc phải có PSRAM dung lượng lớn để làm bộ đệm chứa khung hình video).
   * Tích hợp cổng USB OTG hỗ trợ chế độ USB Host.
2. **Cáp chuyển đổi & Nguồn ngoài 5V-3A:**
   * Do USB Webcam tiêu thụ dòng điện khá lớn (~300mA - 500mA), việc chỉ lấy nguồn từ cổng USB của máy tính thông qua IC nạp CH340 trên board nhúng sẽ gây sụt áp nghiêm trọng (dẫn tới ESP32-S3 tự động reset liên tục hoặc mất kết nối camera).
   * Giải pháp: Sử dụng nguồn ngoài 5V độc lập cấp trực tiếp vào chân 5V và GND của board để nuôi cả vi điều khiển lẫn cấp dòng cho cổng USB Host nuôi Webcam.
3. **USB Webcam UVC (Genius Facecam 1000X):**
   * Hỗ trợ chuẩn USB Video Class (UVC) không cần cài driver riêng.
   * Xuất luồng ảnh định dạng thô YUY2 qua kết nối USB.
4. **NVIDIA Jetson Nano 8GB Developer Kit:**
   * Bộ xử lý AI chuyên dụng cho các ứng dụng nhúng.
   * Tích hợp GPU NVIDIA Maxwell 128 nhân CUDA mang lại khả năng xử lý song song vượt trội, giúp tăng tốc tối đa tốc độ suy luận mô hình học sâu.

---

## 4. THIẾT KẾ PHẦN MỀM VÀ MÃ NGUỒN CHI TIẾT

### 4.1. Mã nguồn trên vi điều khiển YD-ESP32-S3 (Framework ESP-IDF)
Mã nguồn phát triển trên ESP-IDF sử dụng thư viện host UVC của ESP-IDF (`usb/uvc_host.h`).

**Các bước xử lý chính trên ESP32-S3:**
1. Khởi tạo mạng Wi-Fi và lấy địa chỉ IP tĩnh hoặc động từ Router.
2. Đăng ký driver USB Host và tìm kiếm thiết bị USB UVC Camera kết nối vào cổng USB OTG.
3. Nhận các gói tin hình ảnh dạng YUY2 (độ phân giải cấu hình `160x120` ở tốc độ 10 FPS để tránh tràn bộ nhớ đệm).
4. Thực hiện chuyển đổi dữ liệu pixel từ YUY2 sang RGB qua hàm tối ưu.
5. Sử dụng thư viện `toojpeg` để nén mảng RGB thành ảnh JPEG (tiết kiệm dung lượng lưu trữ bộ đệm).
6. Khởi động HTTP Server và thiết lập endpoint stream phát luồng MJPEG liên tục cho client.

*Đoạn mã cấu hình UVC Host và xử lý YUY2 trong `main.cpp`:*
```cpp
// Cấu hình thông số đọc khung hình từ Webcam UVC
#define FRAME_H_RES  160
#define FRAME_V_RES  120
#define FRAME_FORMAT UVC_VS_FORMAT_YUY2
#define FRAME_FPS    10

// Hàm chuyển đổi YUY2 sang RGB
static void yuy2_to_rgb(const uint8_t *yuy2, uint8_t *rgb, int width, int height) {
    int yIdx = 0, rgbIdx = 0;
    for (int i = 0; i < width * height; i += 2) {
        int y0 = yuy2[yIdx];
        int u  = yuy2[yIdx+1] - 128;
        int y1 = yuy2[yIdx+2];
        int v  = yuy2[yIdx+3] - 128;
        yIdx += 4;

        int r0 = y0 + 1.402f * v;
        int g0 = y0 - 0.344136f * u - 0.714136f * v;
        int b0 = y0 + 1.772f * u;

        int r1 = y1 + 1.402f * v;
        int g1 = y1 - 0.344136f * u - 0.714136f * v;
        int b1 = y1 + 1.772f * u;

        rgb[rgbIdx]   = (r0 < 0) ? 0 : ((r0 > 255) ? 255 : r0);
        rgb[rgbIdx+1] = (g0 < 0) ? 0 : ((g0 > 255) ? 255 : g0);
        rgb[rgbIdx+2] = (b0 < 0) ? 0 : ((b0 > 255) ? 255 : b0);

        rgb[rgbIdx+3] = (r1 < 0) ? 0 : ((r1 > 255) ? 255 : r1);
        rgb[rgbIdx+4] = (g1 < 0) ? 0 : ((g1 > 255) ? 255 : g1);
        rgb[rgbIdx+5] = (b1 < 0) ? 0 : ((b1 > 255) ? 255 : b1);

        rgbIdx += 6;
    }
}
```

### 4.2. Mã nguồn Edge AI trên Jetson Nano (`edge_inference.py`)
Mã nguồn Python chạy trên Jetson Nano sử dụng OpenCV để kết nối tới IP HTTP stream của ESP32-S3, kéo frame hình ảnh liên tục và đưa vào mô hình YOLOv8 để dự đoán:

```python
import cv2
import time
from ultralytics import YOLO

# Cấu hình địa chỉ IP của ESP32 Stream
ESP32_STREAM_URL = "http://172.20.205.137/" 
MODEL_PATH = "yolov8n.pt" # Sử dụng model YOLOv8 Nano

def main():
    print("[HỆ THỐNG] Đang tải mô hình YOLOv8...")
    model = YOLO(MODEL_PATH)
    print("[HỆ THỐNG] Tải mô hình thành công.")

    print(f"[HỆ THỐNG] Đang kết nối tới stream tại: {ESP32_STREAM_URL}")
    cap = cv2.VideoCapture(ESP32_STREAM_URL)

    if not cap.isOpened():
        print("[LỖI] Không thể mở luồng video. Hãy kiểm tra kết nối mạng!")
        return

    while True:
        start_time = time.time()
        ret, frame = cap.read()

        if not ret:
            print("[CẢNH BÁO] Không nhận được khung hình. Đang thử kết nối lại...")
            cap.release()
            time.sleep(2)
            cap = cv2.VideoCapture(ESP32_STREAM_URL)
            continue

        # Chạy suy luận AI trên GPU CUDA của Jetson Nano
        results = model(frame, device=0, verbose=False)

        # Vẽ khung bounding box lên ảnh
        annotated_frame = results[0].plot()

        # Tính toán FPS
        fps = 1.0 / (time.time() - start_time)
        cv2.putText(annotated_frame, f"FPS: {fps:.1f}", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        # Hiển thị
        cv2.imshow("Jetson Nano Edge AI Monitor", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
```

---

## 5. THỬ NGHIỆM VÀ KẾT QUẢ
### 5.1. Kết quả truyền tải luồng hình ảnh
* **Độ ổn định:** YD-ESP32-S3 giữ kết nối Wi-Fi liên tục tốt. Việc truyền tải ảnh `160x120` ở tốc độ 10 FPS chạy ổn định, không bị nghẽn mạng hay sụt nguồn khi được hỗ trợ cấp nguồn ngoài 5V.
* **Thời gian trễ truyền dẫn (Latency):** Độ trễ truyền ảnh qua mạng nội bộ dao động từ **80ms - 150ms**, đảm bảo tính thời gian thực tốt.

### 5.2. Kết quả tăng tốc phần cứng AI trên Jetson Nano 8GB
Thực hiện so sánh tốc độ suy luận mô hình YOLOv8-Nano trên Jetson Nano qua các chế độ xử lý khác nhau:

| STT | Chế độ chạy mô hình | Tốc độ xử lý (FPS) | Độ trễ suy luận | Đánh giá khả năng đáp ứng |
| :---: | :--- | :---: | :---: | :--- |
| 1 | **CPU duy nhất** (PyTorch) | 2 - 3 FPS | ~350 ms | Rất chậm, giật lag |
| 2 | **GPU CUDA** (PyTorch) | 12 - 15 FPS | ~70 ms | Khá mượt mà, đáp ứng tốt |
| 3 | **TensorRT Engine (FP16)** | **25 - 30 FPS** | **~30 ms** | Cực kỳ mượt mà, tối ưu nhất |

---

## 6. KẾT LUẬN
* **Ưu điểm:**
  1. Xây dựng thành công mô hình hệ thống Edge AI hoàn chỉnh: từ thu thập dữ liệu thô (YD-ESP32-S3 UVC Camera) cho đến truyền mạng (HTTP Stream Wi-Fi) và xử lý suy luận thông minh tại biên (NVIDIA Jetson Nano GPU).
  2. Khắc phục được lỗi sụt áp kinh điển của USB Host trên ESP32 nhờ thiết kế mạch cấp nguồn ngoài 5V độc lập.
* **Hạn chế và hướng cải tiến:**
  * Do bộ nhớ RAM và băng thông xử lý CPU của ESP32-S3 bị giới hạn khi phải thực hiện giải mã YUY2 và nén TooJPEG bằng phần mềm, độ phân giải ảnh hiện tại mới chỉ đạt `160x120`. 
  * Hướng cải tiến: Đổi sang USB Webcam hỗ trợ nén JPEG cứng (đầu ra MJPEG trực tiếp) để ESP32-S3 chỉ việc nhận gói tin JPEG sẵn có và đẩy qua HTTP Server, nâng độ phân giải lên HD 720p/1080p ở tốc độ 30 FPS dễ dàng.
