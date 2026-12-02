import csv
from docx import Document

def export_to_csv(path, requirements):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Type', 'Domain', 'Requirement'])
        for req in requirements:
            writer.writerow([
                req.get('id', ''),
                req['type'],
                req['domain'],
                req['text']
            ])

def export_to_docx(path, requirements):
    doc = Document()
    doc.add_heading('Generated Requirements', level=1)
    
    table = doc.add_table(rows=1, cols=4)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'ID'
    hdr_cells[1].text = 'Type'
    hdr_cells[2].text = 'Domain'
    hdr_cells[3].text = 'Requirement'

    for req in requirements:
        row_cells = table.add_row().cells
        row_cells[0].text = req.get('id', '')
        row_cells[1].text = req['type']
        row_cells[2].text = req['domain']
        row_cells[3].text = req['text']

    doc.save(path)
