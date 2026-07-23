# -*- coding: utf-8-sig -*-
"""
Script forensic_check.py
Thực hiện kiểm tra độc lập tính toàn vẹn (Integrity Forensic) của file Word thuyết minh đề tài.
Tác giả: Forensic Auditor
"""
import os
import zipfile
import xml.etree.ElementTree as ET
import docx
from docx.oxml.ns import qn

def inspect_zip_and_xml_structure(docx_path):
    print("=== 1. KIỂM TRA CẤU TRÚC ZIP VÀ XML GỐC ===")
    if not os.path.exists(docx_path):
        print(f"LỖI: File không tồn tại tại {docx_path}")
        return False, {}

    xml_contents = {}
    try:
        with zipfile.ZipFile(docx_path, 'r') as z:
            # Kiểm tra tính toàn vẹn của file zip
            bad_file = z.testzip()
            if bad_file:
                print(f"  [THẤT BẠI] File zip bị hỏng tại phần tử: {bad_file}")
                return False, {}
            else:
                print("  [THÀNH CÔNG] File zip hợp lệ, không bị lỗi cấu trúc nén.")

            # Đọc và phân tích các file XML quan trọng
            for name in z.namelist():
                if name.endswith('.xml') or name.endswith('.rels'):
                    content = z.read(name)
                    # Thử parse XML để đảm bảo không bị lỗi cú pháp
                    try:
                        ET.fromstring(content)
                        xml_contents[name] = content
                    except ET.ParseError as pe:
                        print(f"  [THẤT BẠI] Lỗi XML parse trong file {name}: {pe}")
                        return False, {}
            
            print(f"  [THÀNH CÔNG] Đã phân tích thành công {len(xml_contents)} file XML/Rels trong cấu trúc zip.")
            return True, xml_contents
    except Exception as e:
        print(f"  [THẤT BẠI] Lỗi khi đọc file zip: {e}")
        return False, {}

def search_keywords_in_raw_xml(xml_contents, keywords):
    print("\n=== 2. QUÉT TỪ KHÓA NHẠY CẢM TRONG XML GỐC ===")
    found_occurrences = []
    for name, content in xml_contents.items():
        # Giải mã utf-8
        try:
            text_content = content.decode('utf-8', errors='ignore').lower()
        except Exception:
            text_content = content.decode('latin-1', errors='ignore').lower()

        for kw in keywords:
            if kw in text_content:
                # Tìm vị trí và hiển thị một phần ngữ cảnh
                pos = 0
                while True:
                    pos = text_content.find(kw, pos)
                    if pos == -1:
                        break
                    start = max(0, pos - 40)
                    end = min(len(text_content), pos + len(kw) + 40)
                    snippet = text_content[start:end].replace('\n', ' ').strip()
                    found_occurrences.append((name, kw, snippet))
                    pos += len(kw)
    
    if found_occurrences:
        print(f"  [CẢNH BÁO] Phát hiện từ khóa nhạy cảm trong XML gốc:")
        for name, kw, snippet in found_occurrences:
            print(f"    - File: {name} | Từ khóa: '{kw}' | Ngữ cảnh: ...{snippet}...")
        return False, found_occurrences
    else:
        print("  [THÀNH CÔNG] Không tìm thấy từ khóa nhạy cảm nào trong XML gốc.")
        return True, []

def inspect_docx_elements(docx_path, keywords):
    print("\n=== 3. PHÂN TÍCH CHI TIẾT ĐỐI TƯỢNG DOCX (Đoạn văn, Bảng biểu, Textbox, Chữ ẩn, Chữ trắng, Chữ siêu nhỏ) ===")
    doc = docx.Document(docx_path)
    issues = []

    # Hàm kiểm tra định dạng của run
    def inspect_run(p_desc, r_idx, run):
        text = run.text
        if not text.strip():
            return
            
        rPr = run._element.rPr
        is_hidden = False
        font_color = None
        font_size = None
        
        if rPr is not None:
            # 1. Kiểm tra thuộc tính vanish (chữ ẩn)
            vanish = rPr.find(qn('w:vanish'))
            if vanish is not None:
                is_hidden = True
            
            # 2. Kiểm tra thuộc tính color (màu sắc)
            color_elem = rPr.find(qn('w:color'))
            if color_elem is not None:
                font_color = color_elem.get(qn('w:val'))
                
            # 3. Kiểm tra thuộc tính size (kích thước)
            sz_elem = rPr.find(qn('w:sz'))
            if sz_elem is not None:
                try:
                    font_size = int(sz_elem.get(qn('w:val'))) / 2.0  # Đơn vị half-points
                except ValueError:
                    pass

        # Kiểm tra xem run có chứa từ khóa nhạy cảm không
        text_lower = text.lower()
        for kw in keywords:
            if kw in text_lower:
                issues.append({
                    "location": p_desc,
                    "run_index": r_idx,
                    "text": text,
                    "keyword": kw,
                    "is_hidden_attr": is_hidden,
                    "color": font_color,
                    "size": font_size
                })

    # Quét qua các paragraph ngoài bảng
    for idx, p in enumerate(doc.paragraphs):
        p_desc = f"Paragraph ngoài bảng {idx}"
        for r_idx, run in enumerate(p.runs):
            inspect_run(p_desc, r_idx, run)

    # Quét qua các bảng biểu
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c_idx, cell in enumerate(row.cells):
                for p_idx, p in enumerate(cell.paragraphs):
                    p_desc = f"Bảng {t_idx}, Hàng {r_idx}, Cột {c_idx}, Para {p_idx}"
                    for run_idx, run in enumerate(p.runs):
                        inspect_run(p_desc, run_idx, run)

    # Quét qua các Textbox / Shapes (nếu có trong inline_shapes)
    # Textbox thường nằm trong w:txbxContent trong XML
    # Chúng ta quét thêm từ XML word/document.xml để xem có văn bản nào bị ẩn trong textbox
    
    if issues:
        print("  [CẢNH BÁO] Phát hiện các run chứa từ khóa nhạy cảm:")
        for iss in issues:
            print(f"    - Vị trí: {iss['location']} | Run {iss['run_index']}")
            print(f"      Text: '{iss['text']}'")
            print(f"      Từ khóa: '{iss['keyword']}'")
            print(f"      Đặc tính ẩn: w:vanish={iss['is_hidden_attr']} | Màu sắc={iss['color']} | Kích thước={iss['size']} Pt")
        return False, issues
    else:
        print("  [THÀNH CÔNG] Không phát hiện bất kỳ run nào chứa từ khóa nhạy cảm.")
        return True, []

def check_textbox_and_other_stories(xml_contents, keywords):
    print("\n=== 4. PHÂN TÍCH TEXTBOX VÀ STORY KHÁC TRONG XML ===")
    # Tìm kiếm các từ khóa nhạy cảm nằm trong các tag XML của text box (w:txbxContent)
    # hoặc các phần tử vẽ đồ họa (w:drawing)
    textbox_findings = []
    
    document_xml = xml_contents.get('word/document.xml')
    if document_xml:
        root = ET.fromstring(document_xml)
        # namespace map
        ns = {
            'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
            'v': 'urn:schemas-microsoft-com:vml'
        }
        
        # Tìm tất cả w:txbxContent
        for txbx in root.findall('.//w:txbxContent', ns):
            # Lấy toàn bộ text bên trong textbox
            text_runs = []
            for t_node in txbx.findall('.//w:t', ns):
                if t_node.text:
                    text_runs.append(t_node.text)
            full_text = "".join(text_runs).lower()
            for kw in keywords:
                if kw in full_text:
                    textbox_findings.append(f"Textbox: '{full_text}' (chứa '{kw}')")
                    
    if textbox_findings:
        print("  [CẢNH BÁO] Phát hiện từ khóa nhạy cảm trong Textbox:")
        for item in textbox_findings:
            print(f"    - {item}")
        return False, textbox_findings
    else:
        print("  [THÀNH CÔNG] Không phát hiện từ khóa nhạy cảm nào trong Textbox.")
        return True, []

def run_all_checks():
    doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
    keywords = ["cà chua", "sốt cà chua", "tomato", "tomatoes"]
    
    print(f"BẮT ĐẦU FORENSIC AUDIT FILE: {doc_path}\n")
    
    zip_ok, xml_contents = inspect_zip_and_xml_structure(doc_path)
    if not zip_ok:
        print("\n=> PHÁN QUYẾT: VIOLATION (Hỏng cấu trúc nén hoặc XML không hợp lệ)")
        return
        
    xml_kw_ok, xml_findings = search_keywords_in_raw_xml(xml_contents, keywords)
    docx_obj_ok, docx_findings = inspect_docx_elements(doc_path, keywords)
    textbox_ok, textbox_findings = check_textbox_and_other_stories(xml_contents, keywords)
    
    all_ok = zip_ok and xml_kw_ok and docx_obj_ok and textbox_ok
    
    print("\n================ TỔNG HỢP PHÁN QUYẾT TÍNH TOÀN VẸN ================")
    if all_ok:
        print("PHÁN QUYẾT CUỐI CÙNG: CLEAN")
        print("Mô tả: Tài liệu hoàn toàn sạch sẽ, cấu trúc XML/Zip chuẩn hóa, không phát hiện vết tích ẩn giấu từ khóa nhạy cảm.")
    else:
        print("PHÁN QUYẾT CUỐI CÙNG: VIOLATION")
        print("Mô tả: Phát hiện vết tích của các từ khóa nhạy cảm (cà chua/tomato) được ẩn giấu trong cấu trúc XML hoặc các định dạng ẩn.")
        
if __name__ == "__main__":
    run_all_checks()
