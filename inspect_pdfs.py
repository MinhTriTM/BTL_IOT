# -*- coding: utf-8-sig -*-
import os
import fitz # PyMuPDF

pdf_dir = r"D:\IOT_NDNAM\Schoolar\Trần Đức Tường"
files = [f for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf")]

with open("pdf_inspection_result.txt", "w", encoding="utf-8-sig") as out:
    for filename in files:
        filepath = os.path.join(pdf_dir, filename)
        out.write(f"==================================================\n")
        out.write(f"FILE: {filename}\n")
        out.write(f"==================================================\n")
        try:
            doc = fitz.open(filepath)
            out.write(f"Số trang: {len(doc)}\n\n")
            # Trích xuất trang 1
            if len(doc) > 0:
                page1 = doc[0]
                text1 = page1.get_text()
                out.write("--- TRANG 1 TEXT (TRÍCH ĐOẠN 1500 ký tự đầu) ---\n")
                out.write(text1[:1500] + "\n\n")
            
            # Trích xuất trang cuối để xem số trang nếu cần thiết
            if len(doc) > 1:
                page_last = doc[-1]
                text_last = page_last.get_text()
                out.write("--- TRANG CUỐI TEXT (TRÍCH ĐOẠN 500 ký tự đầu) ---\n")
                out.write(text_last[:500] + "\n\n")
            doc.close()
        except Exception as e:
            out.write(f"Lỗi khi đọc file: {str(e)}\n\n")

print("Đã trích xuất thông tin các file PDF ra pdf_inspection_result.txt")
