# -*- coding: utf-8-sig -*-
import docx

doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
doc = docx.Document(doc_path)

cell = doc.tables[0].rows[18].cells[0]

print("=== KIỂM TRA IN NGHIÊNG (ITALIC) CỦA CÁC RUNS ===")

# Kiểm tra mục 10.1 (Paragraph 2)
p2 = cell.paragraphs[2]
print(f"\nParagraph 2 (Mục 10.1): Có {len(p2.runs)} runs.")
for i, r in enumerate(p2.runs):
    print(f"  Run {i} (chữ nghiêng: {r.italic}): {r.text[:60]}...")

# Kiểm tra mục 10.2 (Paragraph 5 & 6)
p5 = cell.paragraphs[5]
print(f"\nParagraph 5 (Mục 10.2 - đoạn 1): Có {len(p5.runs)} runs.")
for i, r in enumerate(p5.runs):
    print(f"  Run {i} (chữ nghiêng: {r.italic}): {r.text[:60]}...")

p6 = cell.paragraphs[6]
print(f"\nParagraph 6 (Mục 10.2 - đoạn 2): Có {len(p6.runs)} runs.")
for i, r in enumerate(p6.runs):
    print(f"  Run {i} (chữ nghiêng: {r.italic}): {r.text[:60]}...")

# Kiểm tra một số tài liệu tham khảo (Paragraph 9 đến 24)
print("\n=== KIỂM TRA MỘT SỐ TÀI LIỆU THAM KHẢO ===")
for p_idx in range(9, 13):
    p = cell.paragraphs[p_idx]
    print(f"Paragraph {p_idx} (Tài liệu tham khảo): Có {len(p.runs)} runs.")
    for i, r in enumerate(p.runs):
         print(f"  Run {i} (chữ nghiêng: {r.italic}): {r.text[:80]}...")
