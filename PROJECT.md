# Dự án: Hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ

## Kiến trúc và Cấu trúc Tài liệu
- **Tài liệu đích**: `1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`
- **Phương pháp sửa đổi**: Sử dụng script Python với thư viện `python-docx` để truy cập trực tiếp vào cấu trúc XML của file Word. Điều này đảm bảo:
  - Giữ nguyên phông chữ Times New Roman 13 Pt cho tất cả các đoạn văn và ô bảng biểu mới hoặc được chỉnh sửa.
  - Giữ nguyên cấu trúc bảng biểu phức tạp trong mục 10.
  - Không phá vỡ các định dạng học thuật khác của Trường Đại học Đồng Tháp.

## Danh sách Milestones
| # | Tên Milestone | Phạm vi công việc | Phụ thuộc | Trạng thái |
|---|---------------|-------------------|-----------|------------|
| 1 | M1: Khảo sát tài liệu | Khảo sát thuyết minh gốc và các tài liệu tham khảo trong thư mục Schoolar | Không | DONE |
| 2 | M2: Thiết kế & Code chỉnh sửa | Viết script Python tự động chỉnh sửa file Word để chèn 2 đoạn văn tổng quan và 16 tài liệu tham khảo chuẩn IEEE | M1 | PLANNED |
| 3 | M3: Chạy script & Sửa đổi | Thực hiện chạy script sửa đổi trực tiếp trên file Word mục tiêu và kiểm tra lỗi | M2 | PLANNED |
| 4 | M4: Kiểm định và Đánh giá | Sử dụng Challenger, Reviewer và Forensic Auditor để kiểm tra tính toàn vẹn và độ chính xác của file Word | M3 | PLANNED |

## Hợp đồng Giao diện (Interface Contracts)
- **Script sửa đổi Word** (`modify_doc.py`):
  - **Đầu vào**: File Word gốc `1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx` và các đoạn văn, tài liệu tham khảo đề xuất từ Explorer.
  - **Đầu ra**: File Word đã được cập nhật nằm đúng vị trí ban đầu, bảo toàn định dạng Times New Roman 13 Pt và cấu trúc bảng biểu.
  - **Cơ chế kiểm soát lỗi**: Thực hiện ghi tạm ra file `.tmp` trước khi đổi tên thay thế (atomic write) để tránh làm hỏng file gốc khi có sự cố.

## Bố cục Mã nguồn & Tài liệu (Code Layout)
- Thư mục gốc: `D:\IOT_NDNAM\`
  - `1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx` (File Word thuyết minh gốc)
  - `Schoolar/` (Thư mục chứa tài liệu học thuật đầu vào)
  - `.agents/` (Metadata của các đại lý)
    - `orchestrator/` (Nơi chứa plan.md, progress.md, briefing.md)
    - `explorer_1/` (Báo cáo handoff.md của Explorer 1)
    - `worker_1/` (Môi trường làm việc của Worker 1)
