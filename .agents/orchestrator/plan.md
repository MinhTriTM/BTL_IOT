# Kế hoạch chi tiết hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ

## 1. Kết quả khảo sát (M1)
- **Tài liệu gốc**: `1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx` không chứa các từ khóa nhạy cảm như "cà chua", "sốt cà chua", "tomato".
- **Cấu trúc tài liệu**: Được thiết kế dạng bảng thông tin chi tiết. Mục 10 (Tổng quan nghiên cứu) chứa các đoạn văn tổng quan và danh mục tài liệu tham khảo nằm trong các ô của bảng lớn.
- **Tài liệu học thuật cần tích hợp**:
  - 7 nghiên cứu về nấm Vân Chi đỏ của TS. Trần Đức Tường tại Đại học Đồng Tháp (nuôi trồng vỏ tràm 2019, kháng khuẩn 2022, bảo vệ gan 2023, chống oxy hóa cao phenolic 2024, bảo vệ gan cấp tính 2024, tối ưu chiết xuất triterpenoid 2025).
  - Các nghiên cứu học sâu phân loại nấm (Ahmad 2024, Kerta 2025, I’tisyam 2023, Ketwongsa 2022, v.v.).
- **Đề xuất tích hợp**: Sử dụng đoạn văn và danh mục 16 tài liệu tham khảo IEEE đã được biên soạn bởi Explorer 1 tại `D:\IOT_NDNAM\.agents\explorer_1\handoff.md`.

## 2. Kế hoạch triển khai (M2 & M3)
- **Đại lý thực hiện**: Worker (`teamwork_preview_worker`) sẽ được spawn để lập trình và chạy script tự động chỉnh sửa file Word.
- **Phương pháp kỹ thuật**:
  - Không mở và lưu thủ công bằng Word để tránh làm mất định dạng hoặc thay đổi cấu trúc XML gốc.
  - Sử dụng thư viện `python-docx` trong Python để thao tác lập trình:
    1. Định vị ô chứa nội dung mục 10.1 và chèn đoạn văn tổng quan trong nước mới.
    2. Định vị ô chứa nội dung mục 10.2 và chèn đoạn văn tổng quan ngoài nước mới.
    3. Định vị ô chứa danh mục tài liệu tham khảo và thay thế toàn bộ bằng danh mục 16 tài liệu tham khảo IEEE mới.
    4. Giữ nguyên phông chữ Times New Roman, cỡ chữ 13 Pt cho các văn bản chèn mới.
- **Xác minh nội bộ của Worker**:
  - Worker sẽ kiểm tra file Word đầu ra bằng script Python để kiểm tra sự tồn tại của văn bản mới, tính toàn vẹn của file (không bị hỏng cấu trúc zip/docx) và định dạng phông chữ.

## 3. Quy trình Kiểm định & Nghiệm thu (M4)
- **Đại lý Reviewer**: Spawn Reviewer để kiểm tra trực quan và phân tích cấu trúc file Word sau chỉnh sửa.
- **Đại lý Auditor**: Spawn Forensic Auditor để thực hiện kiểm tra tính toàn vẹn, bảo đảm không có lỗi cheating hay trích dẫn sai lệch.
- **Kích hoạt Victory Auditor**: Sau khi các đại lý nội bộ đánh giá ĐẠT, Project Orchestrator sẽ gửi báo cáo hoàn thành cho Sentinel để kích hoạt Victory Auditor độc lập.
