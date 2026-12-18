import os
import re
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    """Set cell background color."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def apply_font_settings(run, font_name="Times New Roman", size_pt=12, bold=False, italic=False, color_rgb=None):
    """Apply font family, size, bold, and italic styling."""
    run.font.name = font_name
    # Fix for python-docx to ensure font applies correctly to all text runs
    rPr = run._r.get_or_add_rPr()
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rPr.append(rFonts)
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic

def add_paragraph_with_spacing(doc, text="", style=None, line_spacing=1.15, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT):
    """Add a paragraph with custom line and block spacing."""
    p = doc.add_paragraph(style=style)
    p.alignment = align
    p_format = p.paragraph_format
    p_format.line_spacing = line_spacing
    p_format.space_after = Pt(space_after)
    if text:
        run = p.add_run(text)
        apply_font_settings(run)
    return p

def main():
    report_path = r"C:\Users\Mounish Royal\.gemini\antigravity\brain\2ad2ee46-a971-4aa0-b127-1e6c60c041eb\project_report.md"
    output_path = r"C:\Users\Mounish Royal\.gemini\antigravity\scratch\SmartBusProject\Smart_Bus_Project_Report.docx"
    
    if not os.path.exists(report_path):
        print(f"Error: Could not find report at {report_path}")
        return
        
    print(f"Reading project report from: {report_path}")
    with open(report_path, "r", encoding="utf-8") as f:
        content = f.read()

    doc = Document()
    
    # Page setup
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Simple Markdown Parser & Docx builder
    lines = content.split('\n')
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # Table Parsing
        if line.startswith('|') and i < len(lines):
            # Read all rows of the table
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                table_lines.append(lines[i].strip())
                i += 1
            
            # Process table
            headers = [c.strip() for c in table_lines[0].split('|')[1:-1]]
            rows = []
            for tl in table_lines[2:]: # Skip separator
                row_cols = [c.strip() for c in tl.split('|')[1:-1]]
                if row_cols:
                    rows.append(row_cols)
            
            # Create Docx Table
            if headers:
                print(f"Creating table with {len(headers)} columns...")
                t = doc.add_table(rows=len(rows)+1, cols=len(headers))
                t.style = 'Table Grid'
                
                # Header formatting
                hdr_cells = t.rows[0].cells
                for col_idx, text in enumerate(headers):
                    hdr_cells[col_idx].text = text
                    set_cell_background(hdr_cells[col_idx], "F1F5F9")
                    for p in hdr_cells[col_idx].paragraphs:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        for r in p.runs:
                            apply_font_settings(r, font_name="Times New Roman", size_pt=11, bold=True)
                
                # Body formatting
                for row_idx, r_data in enumerate(rows):
                    row_cells = t.rows[row_idx + 1].cells
                    for col_idx, cell_val in enumerate(r_data):
                        # Clean cell markdown bold/italic
                        val_clean = re.sub(r'\*\*(.*?)\*\*', r'\1', cell_val)
                        val_clean = re.sub(r'\*(.*?)\*', r'\1', val_clean)
                        val_clean = val_clean.replace('&nbsp;', ' ')
                        row_cells[col_idx].text = val_clean
                        for p in row_cells[col_idx].paragraphs:
                            p.paragraph_format.line_spacing = 1.15
                            p.paragraph_format.space_after = Pt(2)
                            for r in p.runs:
                                apply_font_settings(r, font_name="Times New Roman", size_pt=11)
            
            doc.add_paragraph() # spacing after table
            continue

        # Skip horizontal rules and empty lines
        if not line or line == "---":
            i += 1
            continue

        # Format Guidelines indicator check (skip in writing to docx)
        if line.startswith('*(') and line.endswith(')*'):
            i += 1
            continue

        # Headings
        if line.startswith('#'):
            h_level = len(line) - len(line.lstrip('#'))
            title_text = line.lstrip('#').strip()
            
            # Clean markdown formatting from title
            title_text = re.sub(r'\*\*(.*?)\*\*', r'\1', title_text)
            
            # Apply heading rules
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(6)
            
            if h_level == 1: # Chapter titles / Main titles
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 1.5
                run = p.add_run(title_text.upper())
                apply_font_settings(run, font_name="Times New Roman", size_pt=16, bold=True)
            elif h_level == 2: # Subheaders
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if title_text.upper() in ["ABSTRACT", "TABLE OF CONTENTS", "REFERENCES", "INTRODUCTION", "PROJECT DESCRIPTION AND GOALS", "TECHNICAL SPECIFICATION", "DESIGN APPROACH AND DETAILS", "METHODOLOGY AND TESTING"] else WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.line_spacing = 1.5
                run = p.add_run(title_text.upper())
                apply_font_settings(run, font_name="Times New Roman", size_pt=16, bold=True)
            elif h_level == 3: # Main sections
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.line_spacing = 1.5
                run = p.add_run(title_text)
                apply_font_settings(run, font_name="Times New Roman", size_pt=14, bold=True)
            else: # Subsection headings
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.line_spacing = 1.15
                run = p.add_run(title_text)
                apply_font_settings(run, font_name="Times New Roman", size_pt=12, bold=True)
            
            # Page Break logic for Chapter main headers
            if h_level == 2 and title_text.upper() in ["TABLE OF CONTENTS", "CHAPTER 1", "CHAPTER 2", "CHAPTER 3", "CHAPTER 4", "CHAPTER 5"]:
                if len(doc.paragraphs) > 1:
                    p.insert_paragraph_before().add_run().add_break()
                    
            i += 1
            continue

        # Bullet List Items
        if line.startswith('*') or line.startswith('-'):
            item_text = line.lstrip('* -').strip()
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(4)
            
            parts = re.split(r'(\*\*.*?\*\*)', item_text)
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    clean_part = part[2:-2]
                    r = p.add_run(clean_part)
                    apply_font_settings(r, font_name="Times New Roman", size_pt=12, bold=True)
                else:
                    r = p.add_run(part)
                    apply_font_settings(r, font_name="Times New Roman", size_pt=12)
            i += 1
            continue

        # Plain Paragraph Text
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(6)
        
        # Check if line is blockquote
        if line.startswith('>'):
            line = line.lstrip('> ').strip()
            p.paragraph_format.left_indent = Inches(0.5)
            
        parts = re.split(r'(\*\*.*?\*\*|\*.*?\*)', line)
        for part in parts:
            if not part:
                continue
            if part.startswith('**') and part.endswith('**'):
                clean_part = part[2:-2]
                r = p.add_run(clean_part)
                apply_font_settings(r, font_name="Times New Roman", size_pt=12, bold=True)
            elif part.startswith('*') and part.endswith('*'):
                clean_part = part[1:-1]
                r = p.add_run(clean_part)
                apply_font_settings(r, font_name="Times New Roman", size_pt=12, italic=True)
            else:
                clean_txt = re.sub(r'\[(.*?)\]\(.*?\)', r'\1', part)
                r = p.add_run(clean_txt)
                apply_font_settings(r, font_name="Times New Roman", size_pt=12)
                
        i += 1

    print(f"Saving generated Word Document to: {output_path}")
    doc.save(output_path)
    
    # Also save to artifacts folder directly for user accessibility
    artifact_copy_path = r"C:\Users\Mounish Royal\.gemini\antigravity\brain\2ad2ee46-a971-4aa0-b127-1e6c60c041eb\Smart_Bus_Project_Report.docx"
    doc.save(artifact_copy_path)
    print(f"Artifact copy saved to: {artifact_copy_path}")

if __name__ == "__main__":
    main()
