# -*- coding: utf-8-sig -*-
import docx

doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
doc = docx.Document(doc_path)

output = []

output.append("=== KẾT QUẢ XÁC MINH FILE WORD SAU CHỈNH SỬA ===")

# 1. Kiểm tra từ khóa nhạy cảm
cac_tu_nhay_cam = ["cà chua", "sốt cà chua", "tomato", "tomatoes"]
phat_hien_nhay_cam = []

for idx, p in enumerate(doc.paragraphs):
    for term in cac_tu_nhay_cam:
        if term in p.text.lower():
            phat_hien_nhay_cam.append(f"Paragraph ngoài bảng {idx}: {p.text[:100]}... (chứa '{term}')")

for t_idx, table in enumerate(doc.tables):
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            for p_idx, p in enumerate(cell.paragraphs):
                for term in cac_tu_nhay_cam:
                    if term in p.text.lower():
                        phat_hien_nhay_cam.append(f"Bảng {t_idx}, Hàng {r_idx}, Cột {c_idx}, Para {p_idx}: {p.text[:100]}... (chứa '{term}')")

if phat_hien_nhay_cam:
    output.append("[THẤT BẠI] Phát hiện vết tích cà chua:")
    for item in phat_hien_nhay_cam:
        output.append("  - " + item)
else:
    output.append("[THÀNH CÔNG] Đã rà soát toàn bộ tài liệu: KHÔNG phát hiện bất kỳ vết tích nào của cà chua/tomato.")

# 2. Kiểm tra cấu trúc bảng biểu
output.append("\n--- KIỂM TRA CẤU TRÚC BẢNG BIỂU ---")
output.append(f"Tổng số bảng biểu: {len(doc.tables)}")
for idx, table in enumerate(doc.tables):
    output.append(f"Bảng {idx}: {len(table.rows)} hàng x {len(table.columns)} cột")

# 3. Kiểm tra chi tiết ô mục 10
output.append("\n--- KIỂM TRA CHI TIẾT Ô MỤC 10 (BẢNG 0, HÀNG 18, CỘT 0) ---")
cell = doc.tables[0].rows[18].cells[0]
output.append(f"Số lượng đoạn văn trong ô: {len(cell.paragraphs)} (Kỳ vọng: 25)")

for idx, p in enumerate(cell.paragraphs):
    text = p.text.strip()
    # Kiểm tra font của paragraph này
    font_names = set()
    font_sizes = set()
    for run in p.runs:
        if run.font.name:
            font_names.add(run.font.name)
        else:
            # Kiểm tra trong XML rFonts
            rPr = run._element.rPr
            if rPr is not None:
                rFonts = rPr.rFonts
                if rFonts is not None:
                    font_names.add(rFonts.get(docx.oxml.ns.qn('w:ascii')) or "None")
        if run.font.size:
            font_sizes.add(run.font.size.pt)
            
    output.append(f"Paragraph {idx} (độ dài {len(text)}):")
    output.append(f"  Nội dung: {p.text[:120]}...")
    output.append(f"  Fonts phát hiện: {list(font_names)}, Sizes phát hiện: {list(font_sizes)}")

with open("verify_result.txt", "w", encoding="utf-8-sig") as f:
    f.write("\n".join(output))

print("Ghi kết quả xác minh ra verify_result.txt thành công!")
