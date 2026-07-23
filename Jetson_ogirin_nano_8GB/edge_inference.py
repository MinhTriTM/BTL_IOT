"""
Dự án: FreshAI - Mushroom Disease Detection using Edge AI
Tác giả: Nhóm sinh viên thực hiện bài tập lớn IoT
Tệp tin: edge_inference.py
Mô tả: 
    Mã nguồn Edge Inference chạy trên NVIDIA Jetson Nano 8GB (hoặc PC).
    Chương trình thực hiện:
      1. Kết nối tới luồng video HTTP stream được phát từ thiết bị đầu cuối YD-ESP32-S3.
      2. Kéo khung hình (frames) liên tục qua OpenCV.
      3. Đưa khung hình vào mô hình học sâu YOLOv8 nhận diện bệnh nấm (mốc xanh, mốc cam,...).
      4. Vẽ bounding box và hiển thị kết quả thời gian thực với FPS được tăng tốc bằng GPU CUDA.
Yêu cầu thư viện:
    pip install opencv-python numpy ultralytics
Chạy chương trình:
    python edge_inference.py
"""

import cv2
import numpy as np
import time
import sys
from ultralytics import YOLO

# ========== CẤU HÌNH THÔNG SỐ HỆ THỐNG ==========
# Địa chỉ IP của luồng HTTP stream phát từ YD-ESP32-S3 (Hãy đổi IP đúng thực tế của bạn)
ESP32_STREAM_URL = "http://172.20.205.137/" 

# Tên/Đường dẫn mô hình YOLOv8 đã huấn luyện nhận diện bệnh nấm
# Mặc định sử dụng yolov8n.pt (Nano) cho tốc độ tốt nhất trên Jetson Nano
MODEL_PATH = "yolov8n.pt" 

def main():
    print("=================================================================")
    print("  FRESHAI - MUSHROOM DISEASE DETECTION WITH JETSON NANO & ESP32  ")
    print("=================================================================")
    
    # 1. Khởi tạo mô hình YOLO
    print("\n[HỆ THỐNG] Đang tải mô hình YOLOv8...")
    try:
        model = YOLO(MODEL_PATH)
        print("[HỆ THỐNG] Tải mô hình thành công.")
    except Exception as e:
        print(f"[LỖI] Không thể tải mô hình từ '{MODEL_PATH}': {e}")
        sys.exit(1)

    # 2. Kết nối tới luồng HTTP Stream của ESP32-S3
    print(f"[HỆ THỐNG] Đang kết nối tới luồng camera ESP32 tại: {ESP32_STREAM_URL}")
    cap = cv2.VideoCapture(ESP32_STREAM_URL)

    if not cap.isOpened():
        print("[LỖI] Không thể mở luồng video. Hãy kiểm tra:")
        print(f"  1. Board ESP32-S3 đã được cấp nguồn ngoài ổn định chưa?")
        print(f"  2. Jetson Nano và ESP32-S3 có cùng kết nối vào một mạng Wi-Fi không?")
        print(f"  3. Địa chỉ IP '{ESP32_STREAM_URL}' có chính xác không?")
        sys.exit(1)

    print("[HỆ THỐNG] Kết nối camera thành công! Nhấn 'q' trên cửa sổ video để THOÁT.")

    # Các biến theo dõi FPS
    prev_time = time.time()
    
    # 3. Vòng lặp đọc khung hình và chạy suy luận AI
    while True:
        start_time = time.time()
        ret, frame = cap.read()

        if not ret:
            print("[CẢNH BÁO] Không nhận được khung hình. Đang thử kết nối lại sau 2 giây...")
            cap.release()
            time.sleep(2)
            cap = cv2.VideoCapture(ESP32_STREAM_URL)
            continue

        # Chạy dự đoán YOLOv8
        # device=0 chỉ định chạy trên nhân GPU CUDA (NVIDIA Maxwell của Jetson Nano)
        # Nếu không có GPU nó sẽ tự động fallback về CPU.
        results = model(frame, device=0, verbose=False)

        # Vẽ bounding box, label và confidence score lên frame
        annotated_frame = results[0].plot()

        # Tính toán FPS
        curr_time = time.time()
        time_diff = curr_time - start_time
        fps = 1.0 / time_diff if time_diff > 0 else 0.0
        
        # Ghi thông số FPS lên góc màn hình
        cv2.putText(annotated_frame, f"FPS: {fps:.1f}", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        
        # Hiển thị số lượng đối tượng phát hiện được (ví dụ bệnh nấm)
        num_detections = len(results[0].boxes)
        if num_detections > 0:
            cv2.putText(annotated_frame, f"Canh bao benh: {num_detections} vet", (10, 60), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            # In cảnh báo ra terminal
            print(f"[CẢNH BÁO] Phát hiện {num_detections} vết bệnh nấm trên bề mặt nông sản!")

        # Hiển thị hình ảnh
        cv2.imshow("FreshAI - Edge Inference Server (Jetson Nano 8GB)", annotated_frame)

        # Bấm 'q' để thoát vòng lặp
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Giải phóng camera và đóng tất cả cửa sổ
    cap.release()
    cv2.destroyAllWindows()
    print("\n[HỆ THỐNG] Đã tắt dịch vụ Edge Inference.")

if __name__ == "__main__":
    main()
