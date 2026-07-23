# BRIEFING — 2026-07-10T00:10:07+07:00

## Mission
Hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ bằng cách in nghiêng tên khoa học và tạp chí khoa học, cập nhật thông tin tài liệu tham khảo chính xác và xây dựng công cụ xác minh tự động.

## 🔒 My Identity
- Archetype: teamwork_preview_worker
- Roles: implementer, qa, specialist
- Working directory: D:\IOT_NDNAM\.agents\worker_2\
- Original parent: 7fbb044d-8ee1-4aba-b1bd-614549464edd
- Milestone: Hoàn thiện thuyết minh đề tài

## 🔒 Key Constraints
- Ngôn ngữ: TIẾNG VIỆT TUYỆT ĐỐI cho toàn bộ suy nghĩ, code comment, tài liệu báo cáo.
- Không được cheat: Không hardcode kết quả kiểm tra, không tạo implementer giả.
- Bảo toàn cấu trúc bảng biểu và phông chữ của Word (Times New Roman 13 Pt).
- Sử dụng ghi đè nguyên tử (atomic write) khi lưu file Word.
- Ghi log và báo cáo minh bạch theo đúng định dạng quy định.

## Current Parent
- Conversation ID: 7fbb044d-8ee1-4aba-b1bd-614549464edd
- Updated: không có

## Task Summary
- **What to build**: 
  - Script Python `modify_doc_v2.py` để chỉnh sửa tự động định dạng và nội dung file Word.
  - Script Python `verify_doc_v2.py` để xác minh tự động các định dạng in nghiêng và loại bỏ từ khóa "cà chua".
- **Success criteria**:
  - In nghiêng thành công tên khoa học (`Pycnoporus sanguineus`, `E. coli`, v.v.) và tạp chí khoa học, luận văn trong danh mục tài liệu tham khảo.
  - Cập nhật chính xác 100% tài liệu tham khảo [1], [3], [4], [9], [10], [11].
  - Giữ nguyên phông chữ Times New Roman 13 Pt cho các phần sửa đổi.
  - Bảo toàn cấu trúc bảng biểu.
  - Script xác minh chạy thành công và báo cáo đúng thực tế.
- **Interface contracts**: Không có
- **Code layout**: D:\IOT_NDNAM\

## Key Decisions Made
- Sử dụng thư viện `python-docx` để thao tác với file Word.
- Chia tách các run trong một paragraph/cell để định dạng in nghiêng riêng biệt cho các từ khóa đích nhằm tránh ảnh hưởng đến định dạng của văn bản xung quanh.

## Artifact Index
- D:\IOT_NDNAM\modify_doc_v2.py — Script chỉnh sửa tự động tài liệu Word.
- D:\IOT_NDNAM\verify_doc_v2.py — Script tự động xác minh kết quả.

## Change Tracker
- **Files modified**: 
  - `D:\IOT_NDNAM\modify_doc_v2.py` — Script chỉnh sửa định dạng in nghiêng và trích dẫn tài liệu tham khảo.
  - `D:\IOT_NDNAM\verify_doc_v2.py` — Script xác minh định dạng in nghiêng, phông chữ, bảng biểu và từ khóa.
  - `D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx` — File Word thuyết minh đề tài.
- **Build status**: PASS
- **Pending issues**: Không có

## Quality Status
- **Build/test result**: PASS (Đã chạy xác minh tự động verify_doc_v2.py thành công 100%)
- **Lint status**: 0 lỗi
- **Tests added/modified**: Sử dụng script xác minh verify_doc_v2.py để stress-test định dạng in nghiêng mức độ ký tự.

## Loaded Skills
- Không có
