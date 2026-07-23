# -*- coding: utf-8-sig -*-
import docx
import os

doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
doc = docx.Document(doc_path)

keywords = ["cà chua", "tomato", "sốt cà", "sốt", "cà", "chua"]

print("=== BẮT ĐẦU QUÉT CHI TIẾT TẤT CẢ PHẦN TỬ ===")

# Quét Paragraphs
for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if not text:
        continue
    for kw in keywords:
        if kw in text.lower():
            print(f"[Đoạn văn {i+1}] Chứa '{kw}': \"{text}\"")

# Quét Tables
for table_idx, table in enumerate(doc.tables):
    for row_idx, row in enumerate(table.rows):
        for col_idx, cell in enumerate(row.cells):
            text = cell.text.strip()
            if not text:
                continue
            # Để tránh in trùng nhiều lần do ô bị merge, chúng ta có thể lưu các text đã check
            for kw in keywords:
                if kw in text.lower():
                    # Chỉ in 120 ký tự xung quanh từ khóa để dễ nhìn
                    idx = text.lower().find(kw)
                    start = max(0, idx - 50)
                    end = min(len(text), idx + 50)
                    snippet = text[start:end].replace('\n', ' ')
                    print(f"[Bảng {table_idx+1}, Hàng {row_idx+1}, Cột {col_idx+1}] Chứa '{kw}': ... {snippet} ...")

print("=== QUÉT HOÀN TẤT ===")
