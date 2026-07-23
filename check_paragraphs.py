# -*- coding: utf-8-sig -*-
import docx

doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
doc = docx.Document(doc_path)

cell = doc.tables[0].rows[18].cells[0]

print("=== NOI DUNG DOAN VAN 10.1 (PARAGRAPH 2) ===")
print(cell.paragraphs[2].text)
print("\n=== NOI DUNG DOAN VAN 10.2 (PARAGRAPH 5) ===")
print(cell.paragraphs[5].text)
print("\n=== NOI DUNG DOAN VAN 10.2 (PARAGRAPH 6) ===")
print(cell.paragraphs[6].text)

print("\n=== KIEM TRA CAC BANG ===")
for idx, table in enumerate(doc.tables):
    print(f"Table {idx}: {len(table.rows)} rows x {len(table.columns)} columns")
    # In kích thước các ô ở một số hàng để kiểm tra tính đồng đều (không bị merge lệch lạc)
    row_lens = [len(row.cells) for row in table.rows]
    print(f"  So cot cua tung hang: {set(row_lens)}")
