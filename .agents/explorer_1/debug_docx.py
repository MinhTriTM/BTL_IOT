# -*- coding: utf-8-sig -*-
import docx

doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
doc = docx.Document(doc_path)
output_path = r"D:\IOT_NDNAM\.agents\explorer_1\docx_raw_content.txt"

with open(output_path, "w", encoding="utf-8-sig") as f:
    f.write("=== TOÀN BỘ ĐOẠN VĂN ===\n")
    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        f.write(f"Đoạn {i+1} | Text: {text}\n")
        
    f.write("\n=== TOÀN BỘ BẢNG BIỂU ===\n")
    for table_idx, table in enumerate(doc.tables):
        f.write(f"\n--- Bảng {table_idx+1} ---\n")
        for row_idx, row in enumerate(table.rows):
            cells_text = [cell.text.strip().replace('\n', ' ') for cell in row.cells]
            f.write(f"Hàng {row_idx+1}: {' | '.join(cells_text)}\n")

print(f"Đã ghi toàn bộ nội dung vào {output_path}")
