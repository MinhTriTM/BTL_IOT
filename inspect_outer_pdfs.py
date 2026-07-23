# -*- coding: utf-8-sig -*-
import os
import fitz

pdf_dir = r"D:\IOT_NDNAM\Schoolar"
files = [f for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf")]

with open("outer_pdf_inspection_result.txt", "w", encoding="utf-8-sig") as out:
    for filename in files:
        filepath = os.path.join(pdf_dir, filename)
        out.write(f"==================================================\n")
        out.write(f"FILE: {filename}\n")
        out.write(f"==================================================\n")
        try:
            doc = fitz.open(filepath)
            out.write(f"Số trang: {len(doc)}\n\n")
            if len(doc) > 0:
                page1 = doc[0]
                text1 = page1.get_text()
                out.write("--- TRANG 1 TEXT (TRÍCH ĐOẠN 1500 ký tự đầu) ---\n")
                out.write(text1[:1500] + "\n\n")
            if len(doc) > 1:
                page_last = doc[-1]
                text_last = page_last.get_text()
                out.write("--- TRANG CUỐI TEXT (TRÍCH ĐOẠN 500 ký tự đầu) ---\n")
                out.write(text_last[:500] + "\n\n")
            doc.close()
        except Exception as e:
            out.write(f"Lỗi: {str(e)}\n\n")

print("Đã trích xuất thông tin các file PDF ngoài ra outer_pdf_inspection_result.txt")
