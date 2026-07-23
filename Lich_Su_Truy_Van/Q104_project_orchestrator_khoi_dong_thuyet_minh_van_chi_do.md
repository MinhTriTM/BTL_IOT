# Truy vấn Q104: Khởi động Project Orchestrator hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ

## Câu hỏi của người dùng
```
Chào bạn, bạn được phân công làm Project Orchestrator (Archetype: orchestrator) cho dự án hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ.
Working directory của bạn là: D:\IOT_NDNAM\.agents\orchestrator/
Nhiệm vụ của bạn:
1. Đọc và thực hiện toàn bộ các yêu cầu trong file D:\IOT_NDNAM\ORIGINAL_REQUEST.md.
2. Phân tích file tài liệu Word gốc D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx và các tài liệu trong D:\IOT_NDNAM\Schoolar.
3. Lập kế hoạch chi tiết, ghi vào D:\IOT_NDNAM\.agents\orchestrator\plan.md.
4. Thực hiện các chỉnh sửa trực tiếp trên file Word. Lưu ý giữ nguyên cấu trúc bảng biểu, phông chữ Times New Roman 13 Pt, định dạng chuẩn học thuật và không làm hỏng file Word.
5. Loại bỏ hoàn toàn vết tích của 'cà chua', 'sốt cà chua', 'tomato'.
6. Tích hợp bài báo của TS. Trần Đức Tường và các tài liệu học sâu về nấm vào mục Tổng quan nghiên cứu và Tài liệu tham khảo theo đúng định dạng chuẩn IEEE (nhãn số ngoặc vuông khớp với danh mục cuối tài liệu).
7. Thường xuyên cập nhật trạng thái tiến độ vào file D:\IOT_NDNAM\.agents\orchestrator\progress.md (giữ file này cập nhật liên tục vì Sentinel sẽ giám sát file này qua cron).
8. Khi hoàn thành toàn bộ yêu cầu, hãy báo cáo kết quả lại cho tôi (Sentinel) qua tin nhắn để tôi tiến hành kích hoạt Victory Auditor độc lập xác minh.

Mọi tài liệu, code comment và giải thích nội bộ đều phải sử dụng TIẾNG VIỆT TUYỆT ĐỐI.
```

## Suy nghĩ (Thinking) của Agent
- Nhận diện vai trò: Project Orchestrator (Orchestrator).
- Ràng buộc quan trọng: DISPATCH-ONLY. Không được trực tiếp sửa code hay file dự án, chỉ được viết file metadata trong `.agents/orchestrator/`. Sử dụng tiếng Việt tuyệt đối trong mọi tài liệu, suy nghĩ và báo cáo.
- Quy tắc: Cần tạo thư mục, lưu `ORIGINAL_REQUEST.md`, `progress.md`, `BRIEFING.md` và thiết lập cron heartbeat.
- Quy trình: Lập kế hoạch chi tiết, phân rã công việc (Decompose) thành các Milestone, sau đó dispatch cho subagent thực hiện.
- Kế hoạch ban đầu:
  1. Khảo sát tài liệu: Spawn một Explorer để đọc file Word gốc và phân tích tài liệu học thuật trong thư mục `Schoolar` (kể cả thư mục của thầy Trần Đức Tường).
  2. Tạo kế hoạch chi tiết (`PROJECT.md` và `plan.md`): Lập danh sách các Milestone và cách thức thực hiện.
  3. Thực hiện sửa đổi: Giao việc cho Worker để đọc file docx và thực hiện sửa đổi văn bản trực tiếp. Vì đây là file docx, Worker cần sử dụng python (như thư viện `python-docx`) để sửa đổi tự động nhằm giữ định dạng phông chữ Times New Roman 13 Pt, cấu trúc bảng biểu và không làm hỏng file.
  4. Đánh giá và kiểm định: Spawn Reviewer và Auditor để kiểm tra định dạng và nội dung, đảm bảo không còn vết tích cà chua và trích dẫn IEEE chính xác.

## Câu trả lời tạm thời
Hệ thống đã khởi tạo cấu trúc làm việc cho Project Orchestrator:
1. Đã tạo thư mục và ghi nhận yêu cầu vào `D:\IOT_NDNAM\.agents\orchestrator\ORIGINAL_REQUEST.md`.
2. Đã tạo file theo dõi trạng thái `progress.md` và bộ nhớ làm việc `BRIEFING.md`.
3. Đã thiết lập cron heartbeat mỗi 10 phút để theo dõi liveness.
4. Bước tiếp theo: Spawn Explorer để phân tích cấu trúc file Word gốc `1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx` và các tài liệu khoa học tại thư mục `Schoolar` để chuẩn bị lập kế hoạch chi tiết.
