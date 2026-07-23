## 2026-07-09T17:05:27Z
<USER_REQUEST>
Chào bạn, bạn được phân công làm Worker (Archetype: teamwork_preview_worker) cho dự án hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ.
Working directory của bạn là: D:\IOT_NDNAM\.agents\worker_1\

Nhiệm vụ của bạn:
1. Đọc kỹ báo cáo bàn giao của Explorer 1 tại: D:\IOT_NDNAM\.agents\explorer_1\handoff.md để lấy thông tin các đoạn văn đề xuất tích hợp vào mục 10.1, 10.2 và danh mục 16 tài liệu tham khảo chuẩn IEEE mới.
2. Viết một script Python (đặt tên là `D:\IOT_NDNAM\modify_doc.py`) để chỉnh sửa tự động file Word `D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`.
   - Script nên sử dụng thư viện `python-docx` (bạn có thể chạy lệnh pip cài đặt nếu hệ thống chưa có).
   - Script phải định vị chính xác các ô bảng biểu chứa Mục 10.1, Mục 10.2 và danh mục Tài liệu tham khảo của thuyết minh gốc.
   - Script thực hiện thay thế/chèn nội dung mới (đoạn văn của TS. Trần Đức Tường ở mục 10.1, đoạn văn học sâu ở mục 10.2, và danh mục 16 tài liệu tham khảo IEEE mới) mà vẫn bảo toàn cấu trúc bảng biểu, phông chữ Times New Roman và cỡ chữ 13 Pt cho tất cả các đoạn văn chèn mới.
   - Để an toàn, script nên thao tác ghi đè nguyên tử (atomic write): ghi ra file tạm `.docx.tmp` trước rồi tiến hành đổi tên đè lên file Word gốc.
3. Chạy script Python này để thực thi cập nhật trực tiếp trên file Word mục tiêu.
4. Rà soát tự động toàn bộ file Word sau chỉnh sửa để đảm bảo:
   - Loại bỏ hoàn toàn vết tích của "cà chua", "sốt cà chua", "tomato". Nếu phát hiện bất kỳ từ nào, script/worker phải chỉnh sửa chúng một cách logic để đồng bộ sang đối tượng nấm Vân Chi đỏ.
   - Đảm bảo phông chữ của văn bản mới là Times New Roman 13 Pt và không làm hỏng cấu trúc bảng biểu.
5. Ghi nhận kết quả, bao gồm cả code script và kết quả xác minh, vào file D:\IOT_NDNAM\.agents\worker_1\handoff.md. Thường xuyên cập nhật D:\IOT_NDNAM\.agents\worker_1\progress.md (đặc biệt là trường 'Last visited' mỗi khi có tiến triển).
6. Gửi tin nhắn hoàn thành cho Project Orchestrator (Parent Conversation ID: 7fbb044d-8ee1-4aba-b1bd-614549464edd).

MANDATORY INTEGRITY WARNING:
> DO NOT CHEAT. All implementations must be genuine. DO NOT
> hardcode test results, create dummy/facade implementations, or
> circumvent the intended task. A Forensic Auditor will independently
> verify your work. Integrity violations WILL be detected and your
> work WILL be rejected.

Ràng buộc:
- Toàn bộ suy nghĩ, mã nguồn, code comment và tài liệu báo cáo phải sử dụng TIẾNG VIỆT TUYỆT ĐỐI.
- Bảo vệ định dạng file Word tối đa.

</USER_REQUEST>
