# Nhật ký truy vấn Q108: Forensic Auditor kiểm tra tính toàn vẹn thuyết minh đề tài NCKH nấm Vân Chi đỏ V2

## 1. Yêu cầu của người dùng

Chào bạn, bạn được phân công làm Forensic Auditor (Archetype: teamwork_preview_auditor) cho dự án hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ.
Working directory của bạn là: D:\IOT_NDNAM\.agents\auditor_2\

Nhiệm vụ của bạn:
1. Độc lập thực hiện kiểm tra tính toàn vẹn (integrity checks) đối với file Word đã chỉnh sửa V2: D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx.
2. Đảm bảo file Word không bị hỏng cấu trúc zip/XML, không có hành vi cheating (giả mạo kết quả, hardcode kết quả hay bỏ qua định dạng).
3. Đưa ra phán quyết tính toàn vẹn (Integrity Verdict) rõ ràng: CLEAN hoặc VIOLATION và cung cấp bằng chứng tương ứng.
4. Ghi kết quả kiểm tra vào file D:\IOT_NDNAM\.agents\auditor_2\handoff.md và cập nhật progress.md thường xuyên.
5. Gửi tin nhắn phản hồi cho Project Orchestrator (Parent Conversation ID: 7fbb044d-8ee1-4aba-b1bd-614549464edd).

Ràng buộc:
- Toàn bộ suy nghĩ, giải thích và tài liệu báo cáo phải sử dụng TIẾNG VIỆT TUYỆT ĐỐI.
- Gửi phán quyết rõ ràng ở đầu báo cáo.

---

## 2. Suy nghĩ của Agent (Thinking)

- **Bước 1**: Nhận yêu cầu và cập nhật các file quản lý trạng thái của agent trong `.agents/auditor_2/`. Tạo `ORIGINAL_REQUEST.md`, `BRIEFING.md` và cập nhật `progress.md`.
- **Bước 2**: Đọc mã nguồn các script của nhóm phát triển trước đó (`verify_doc_v2.py`, `check_runs.py`, `check_paragraphs.py`) để hiểu rõ các tiêu chí kiểm tra định dạng và trích dẫn. Đọc báo cáo bàn giao của worker_2 (`worker_2/handoff.md`) để có cái nhìn tổng quan về các thay đổi.
- **Bước 3**: Thiết kế một script kiểm tra độc lập và sâu hơn (`forensic_check.py`) đặt tại thư mục gốc `D:\IOT_NDNAM\` (đảm bảo không vi phạm quy định layout của thư mục `.agents`). Script này sẽ:
  - Kiểm tra tính toàn vẹn cấu trúc file nén Zip (docx thực chất là file nén zip).
  - Thử parse XML gốc của toàn bộ 24 file `.xml` và `.rels` bên trong để kiểm tra lỗi cú pháp XML.
  - Quét tìm từ khóa nhạy cảm (`cà chua`, `sốt cà chua`, `tomato`, `tomatoes`) ở cấp độ dữ liệu thô (raw XML data) nhằm ngăn chặn việc giấu vết bằng font màu trắng (`w:color w:val="FFFFFF"`), văn bản ẩn (`w:vanish`), hoặc nằm ngoài luồng đọc thông thường (trong textbox, shapes, header, footer).
  - Quét chi tiết các `runs` để phát hiện bất thường về định dạng font.
- **Bước 4**: Thực thi kiểm tra độc lập bằng cách chạy `forensic_check.py` và `verify_doc_v2.py` để lấy kết quả.
- **Bước 5**: Đối chiếu kết quả và đưa ra phán quyết tính toàn vẹn cuối cùng:
  - Cả hai script kiểm tra đều báo cáo kết quả thành công và sạch sẽ 100%. Không phát hiện vết tích của từ khóa nhạy cảm nào, cấu trúc zip/XML hoàn toàn nguyên vẹn, phông chữ Times New Roman 13 Pt đồng nhất, các tên khoa học và tạp chí được in nghiêng chuẩn.
  - Phán quyết đưa ra: **CLEAN**.
- **Bước 6**: Ghi báo cáo kiểm tra chi tiết theo cấu trúc 5 phần của Handoff Protocol vào `D:\IOT_NDNAM\.agents\auditor_2\handoff.md` với phán quyết rõ ràng ở đầu.
- **Bước 7**: Gửi tin nhắn phản hồi tới Project Orchestrator thông qua ID `7fbb044d-8ee1-4aba-b1bd-614549464edd` với phán quyết và các tài liệu tham chiếu.

---

## 3. Câu trả lời cuối cùng

**Context**: Thực hiện kiểm tra tính toàn vẹn (integrity checks) độc lập cho file thuyết minh đề tài NCKH nấm Vân Chi đỏ bản V2 (`D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`).

**Content**:
Tôi đã hoàn tất kiểm tra độc lập tính toàn vẹn của file thuyết minh khoa học đã được Worker 2 chỉnh sửa (V2) và đưa ra báo cáo chính thức:
- **PHÁN QUYẾT TÍNH TOÀN VẸN (INTEGRITY VERDICT)**: **CLEAN**
- **Bằng chứng & Kết quả rà soát thực nghiệm**:
  1. **Cấu trúc nén Zip & XML**: Đạt trạng thái hoàn hảo. Lệnh `testzip()` trên tệp tin không phát hiện lỗi nén. 24 tệp XML/Rels trong cấu trúc nội bộ của Word được parse thành công mà không gặp bất kỳ lỗi cú pháp XML nào.
  2. **Rà soát chống gian lận (Anti-cheating)**: Không phát hiện bất kỳ vết tích của từ khóa nhạy cảm nào (`cà chua`, `sốt cà chua`, `tomato`, `tomatoes`) ẩn giấu trong mã nguồn XML gốc, trong các văn bản ẩn (`w:vanish`), chữ màu trắng trùng màu nền (`w:color w:val="FFFFFF"`), hoặc trong các câu chuyện phụ (textbox, shapes).
  3. **Định dạng học thuật & Trích dẫn**:
     - 100% runs mới chỉnh sửa đạt chuẩn phông chữ Times New Roman, kích thước 13 Pt đồng đều.
     - Cấu trúc các bảng biểu (Bảng 0 kích thước 41x16 và Bảng 1 kích thước 4x2) được bảo toàn nguyên vẹn 100%.
     - Các tên khoa học và chủng vi khuẩn trong mục 10.1 được in nghiêng chính xác.
     - Danh mục 16 tài liệu tham khảo chuẩn IEEE được định dạng in nghiêng tạp chí/tập/luận văn chính xác và cập nhật đầy đủ thông tin trích dẫn theo đúng báo cáo của Challenger 1.

Tài liệu báo cáo bàn giao chi tiết (5-Component Handoff Report) đã được ghi nhận đầy đủ tại: `D:\IOT_NDNAM\.agents\auditor_2\handoff.md`.
Nhật ký tiến trình của Auditor 2 được cập nhật tại: `D:\IOT_NDNAM\.agents\auditor_2\progress.md`.

**Action**: Đề nghị Project Orchestrator tiếp nhận phán quyết CLEAN này để hoàn tất Milestone 4 (Kiểm định và Đánh giá) và đóng dự án.
