# -*- coding: utf-8-sig -*-
import docx

doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
doc = docx.Document(doc_path)
cell = doc.tables[0].rows[18].cells[0]

with open("paragraphs_text.txt", "w", encoding="utf-8-sig") as f:
    for idx, p in enumerate(cell.paragraphs):
        f.write(f"--- Paragraph {idx} ---\n")
        f.write(p.text + "\n\n")

print("Dumped paragraphs text to paragraphs_text.txt")
