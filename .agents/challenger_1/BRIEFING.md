# BRIEFING — 2026-07-10T00:08:15+07:00

## Mission
Kiểm chứng thực nghiệm tính chính xác của file Word thuyết minh đề tài nấm Vân Chi đỏ và xác minh chéo tính chính xác của các trích dẫn học thuật (đặc biệt là của TS. Trần Đức Tường).

## 🔒 My Identity
- Archetype: teamwork_preview_challenger
- Roles: critic, specialist
- Working directory: D:\IOT_NDNAM\.agents\challenger_1\
- Original parent: 7fbb044d-8ee1-4aba-b1bd-614549464edd
- Milestone: Hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ
- Instance: 1 of 1

## 🔒 Key Constraints
- Review-only — do NOT modify implementation code (chỉ chạy và phân tích, không sửa đổi code dự án hoặc tài liệu Word gốc).
- Toàn bộ suy nghĩ, giải thích và tài liệu báo cáo phải sử dụng TIẾNG VIỆT TUYỆT ĐỐI.
- Tự động ghi log tương tác vào thư mục Lich_Su_Truy_Van dưới dạng file Q[n]_[Ten_Cau_Hoi].md.

## Current Parent
- Conversation ID: 7fbb044d-8ee1-4aba-b1bd-614549464edd
- Updated: not yet

## Review Scope
- **Files to review**:
  - `D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`
  - `D:\IOT_NDNAM\verify_doc.py`
  - `D:\IOT_NDNAM\verify_result.txt`
  - Thư mục `D:\IOT_NDNAM\Schoolar\Trần Đức Tường` chứa các file PDF trích dẫn.
- **Interface contracts**: `D:\IOT_NDNAM\PROJECT.md`
- **Review criteria**:
  - Sự chính xác của định dạng Word, font chữ và việc loại bỏ từ khóa "cà chua".
  - Tính chính xác và nhất quán của các nhãn trích dẫn [1] đến [16] trong văn bản mục 10.1 và 10.2 so với danh mục Tài liệu tham khảo.
  - Đối chiếu thông tin thư mục học thuật (tên bài báo, tác giả, tạp chí, năm, số trang) của TS. Trần Đức Tường [1]-[7] với các file PDF thực tế.

## Key Decisions Made
- Chạy script `verify_doc.py` để lấy log và phân tích thực nghiệm file Word.
- Đọc nội dung file Word bằng code Python (hoặc công cụ đọc docx) để phân tích trích dẫn ngoặc vuông `[1]` đến `[16]`.
- Phân tích và trích xuất thông tin các file PDF trong thư mục của TS. Trần Đức Tường để so sánh với danh mục tài liệu tham khảo.

## Artifact Index
- `D:\IOT_NDNAM\.agents\challenger_1\progress.md` — Theo dõi tiến độ công việc.
- `D:\IOT_NDNAM\.agents\challenger_1\handoff.md` — Báo cáo kết quả kiểm chứng và xác minh chéo.
