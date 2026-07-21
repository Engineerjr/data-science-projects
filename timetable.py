import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

def create_excel_timetable(filename="weekly_timetable.xlsx"):
    # 1. Define the structural layout: Time slots and Days
    time_slots = [
        "08:00 AM - 09:30 AM",
        "09:30 AM - 11:00 AM",
        "11:00 AM - 11:30 AM",  # Break
        "11:30 AM - 01:00 PM",
        "01:00 PM - 02:00 PM",  # Lunch
        "02:00 PM - 03:30 PM",
        "03:30 PM - 05:00 PM"
    ]
    
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    
    # 2. Initialize a blank schedule matrix
    data = {day: [""] * len(time_slots) for day in days}
    df = pd.DataFrame(data, index=time_slots)
    
    # 3. Populate sample routine data
    df.loc["08:00 AM - 09:30 AM", "Monday"] = "Mathematics"
    df.loc["08:00 AM - 09:30 AM", "Wednesday"] = "Mathematics"
    df.loc["09:30 AM - 11:00 AM", "Tuesday"] = "Physics Lecture"
    df.loc["09:30 AM - 11:00 AM", "Thursday"] = "Biology Lab"
    df.loc["11:30 AM - 01:00 PM", "Friday"] = "Computer Science"
    df.loc["02:00 PM - 03:30 PM", "Monday"] = "History Class"
    df.loc["03:30 PM - 05:00 PM", "Thursday"] = "Team Meeting"
    
    # Set recurring fixed breaks across all days
    df.loc["11:00 AM - 11:30 AM", :] = "COFFEE BREAK"
    df.loc["01:00 PM - 02:00 PM", :] = "LUNCH BREAK"

    # 4. Export data and format the visual layout with openpyxl
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name="Timetable", index_label="Time / Day")
        
        # Access the raw openpyxl worksheet objects
        workbook = writer.book
        worksheet = writer.sheets["Timetable"]
        
        # Define design styles
        font_header = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
        font_body = Font(name="Segoe UI", size=10, bold=False)
        font_break = Font(name="Segoe UI", size=10, italic=True, bold=True, color="555555")
        
        fill_header = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid") # Dark Navy
        fill_break = PatternFill(start_color="EFEFEF", end_color="EFEFEF", fill_type="solid")  # Light Gray
        fill_even_row = PatternFill(start_color="F2F5F8", end_color="F2F5F8", fill_type="solid") # Subtle Blue-Gray Tint
        
        thin_border_side = Side(border_style="thin", color="D3D3D3")
        border_all = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
        
        align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
        align_left = Alignment(horizontal="left", vertical="center")

        # Apply styling across cells
        for row_idx, row in enumerate(worksheet.iter_rows(min_row=1, max_row=worksheet.max_row, min_col=1, max_col=worksheet.max_column)):
            for col_idx, cell in enumerate(row):
                
                # Format Header Row (Row 1) and Header Column (Column 1)
                if row_idx == 0 or col_idx == 0:
                    cell.font = font_header
                    cell.fill = fill_header
                    cell.alignment = align_center
                else:
                    # Format standard body data cells
                    cell.font = font_body
                    cell.alignment = align_center
                    cell.border = border_all
                    
                    # Distinguish Break rows from normal items
                    if "BREAK" in str(cell.value):
                        cell.font = font_break
                        cell.fill = fill_break
                    # Apply zebra striping to empty/active schedule rows for clarity
                    elif row_idx % 2 == 0:
                        cell.fill = fill_even_row

        # Auto-adjust column widths dynamically to prevent text clipping
        for col in worksheet.columns:
            max_len = max(len(str(cell.value or '')) for cell in col)
            col_letter = get_column_letter(col[0].column)
            worksheet.column_dimensions[col_letter].width = max(max_len + 4, 15)
            
        # Give the Time tracking column a bit more structural breathing room
        worksheet.column_dimensions['A'].width = 24
        
        # Set uniform row heights
        worksheet.row_dimensions[1].height = 28 # Header row
        for r in range(2, worksheet.max_row + 1):
            worksheet.row_dimensions[r].height = 24

    print(f"Success! Your timetable has been saved as '{filename}'.")

if __name__ == "__main__":
    create_excel_timetable()
