import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill, Side, Border
from openpyxl.utils import get_column_letter

# Create workbook and sheet
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Exam Timetable"

# Ensure grid lines are visible
ws.views.sheetView[0].showGridLines = True

# Data Content
title_1 = "MSC AMAE AND EEE"
title_2 = "MAY - AUGUST  2026  EXAM  TIMETABLE"

headers = ["DAY", "DATE", "TIME", "UNIT NAME", "UNIT CODE", "LECTURER", "CONTACT NUMBER"]

data = [
    ["MONDAY", "03/08/2026", "10AM - 1PM", "APPLIED MATHEMATICS", "EME 6101", "DR SAM", "254712345678"],
    ["TUESDAY", "04/08/2026", "10AM - 1PM", "SYSTEM MODELLING & SIMULATION", "EME6302", "DR SAM", "254712345678"],
    ["WEDNESDAY", "05/08/2026", "9AM -12 PM", "ENVIRONMENT AND SUSTAINABLE DEVELOPMENT", "EME6104", "PROF.WAWERU", "254716123456"],
    ["WEDNESDAY", "05/08/2026", "1PM-4PM", "ADAPTIVE & INTELLIGENT CONTROL METHODS", "EME 6201", "DR.KAGIRI", "254716123456"],
    ["THURSDAY", "06/08/2026", "10AM - 1 PM", "ENGINEERING RESEARCH METHODOLOGY", "EME6203", "PROF. BOSCO", "254716123456"],
    ["FRIDAY", "07/08/2026", "10AM - 1PM", "PROJECT MANAGEMENT AND PLANNING", "EME6204", "DR. MORRIS", "254716123456"],
]

# Write Titles (Rows 1 & 2)
ws.merge_cells("B1:G1")
ws["B1"] = title_1
ws["B1"].font = Font(name="Calibri", size=22, bold=True)
ws["B1"].alignment = Alignment(horizontal="center", vertical="center")

ws.merge_cells("B2:G2")
ws["B2"] = title_2
ws["B2"].font = Font(name="Calibri", size=18, bold=True)
ws["B2"].alignment = Alignment(horizontal="center", vertical="center")

# Set Row Heights for titles
ws.row_dimensions[1].height = 35
ws.row_dimensions[2].height = 30

# Borders setup
thin_side = Side(style="thin", color="D9D9D9")
thin_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

# Write Headers (Row 3)
for col_idx, header in enumerate(headers, start=1):
    cell = ws.cell(row=3, column=col_idx, value=header)
    cell.font = Font(name="Calibri", size=10, bold=True)
    
    # Alignments matching the original table
    if header in ["DAY", "DATE", "TIME"]:
        cell.alignment = Alignment(horizontal="left", vertical="center")
    elif header in ["UNIT NAME", "UNIT CODE", "LECTURER"]:
        cell.alignment = Alignment(horizontal="center", vertical="center")
    else:  # CONTACT NUMBER
        cell.alignment = Alignment(horizontal="right", vertical="center")
        
    cell.border = thin_border

ws.row_dimensions[3].height = 20

# Write Data Rows (Row 4 onwards)
for row_idx, row_data in enumerate(data, start=4):
    for col_idx, val in enumerate(row_data, start=1):
        cell = ws.cell(row=row_idx, column=col_idx, value=val)
        cell.font = Font(name="Calibri", size=10, bold=True)
        
        # Alignment logic
        if col_idx in [1, 2, 3]:       # DAY, DATE, TIME
            cell.alignment = Alignment(horizontal="left", vertical="center")
        elif col_idx in [4, 5, 6]:     # UNIT NAME, UNIT CODE, LECTURER
            cell.alignment = Alignment(horizontal="center", vertical="center")
        elif col_idx == 7:              # CONTACT NUMBER
            cell.alignment = Alignment(horizontal="right", vertical="center")
            
        cell.border = thin_border
    ws.row_dimensions[row_idx].height = 20

# Auto-adjust column widths with padding
for col in ws.columns:
    max_len = 0
    col_letter = get_column_letter(col[0].column)
    for cell in col:
        # Ignore titles in rows 1 and 2 for column width calculations
        if cell.row > 2 and cell.value:
            max_len = max(max_len, len(str(cell.value)))
    ws.column_dimensions[col_letter].width = max(max_len + 4, 12)

# Save output
wb.save("MSC_AMAE_AND_EEE_Exam_Timetable.xlsx")
print("Excel timetable generated successfully!")