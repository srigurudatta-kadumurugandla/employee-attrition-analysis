"""
report_exporter.py
------------------
Compiles exploratory analysis results and clean dataset into a highly stylized,
multi-sheet Excel workbook using openpyxl. Includes custom typography, cell merging,
harmonious dark navy/light blue coloring, KPI blocks, and auto-adjusted column widths.
This mimics premium consulting-grade deliverable formats.
"""

import os
import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Design Palette Constants
HEADER_FILL = "1B365D"       # Deep Corporate Navy
ZEBRA_FILL = "F4F6F9"        # Very light grey-blue for row alternating
KPI_CARD_FILL = "E8EEF5"     # Soft ice blue for KPI background
HIGHLIGHT_FILL = "FDEDEC"    # Muted light red for critical high-attrition highlights
TEXT_DARK = "333333"         # Dark charcoal for primary text
TEXT_MUTED = "666666"        # Medium grey for secondary labels
BORDER_COLOR = "D3D3D3"      # Light grey for borders

def create_excel_report(analysis_results, clean_csv_path, output_path):
    """
    Exports clean dataset and analysis summaries into a styled Excel workbook.
    """
    print(f"Creating professional Excel report at: {output_path}")
    df_clean = pd.read_csv(clean_csv_path)
    
    # Initialize workbook
    wb = Workbook()
    
    # Setup styles
    font_family = "Segoe UI"
    title_font = Font(name=font_family, size=16, bold=True, color="FFFFFF")
    section_font = Font(name=font_family, size=12, bold=True, color="1B365D")
    header_font = Font(name=font_family, size=10, bold=True, color="FFFFFF")
    data_font = Font(name=font_family, size=10, color=TEXT_DARK)
    bold_data_font = Font(name=font_family, size=10, bold=True, color=TEXT_DARK)
    kpi_label_font = Font(name=font_family, size=9, bold=True, color=TEXT_MUTED)
    kpi_val_font = Font(name=font_family, size=18, bold=True, color="1B365D")
    
    fill_header = PatternFill(start_color=HEADER_FILL, end_color=HEADER_FILL, fill_type="solid")
    fill_zebra = PatternFill(start_color=ZEBRA_FILL, end_color=ZEBRA_FILL, fill_type="solid")
    fill_kpi = PatternFill(start_color=KPI_CARD_FILL, end_color=KPI_CARD_FILL, fill_type="solid")
    fill_alert = PatternFill(start_color=HIGHLIGHT_FILL, end_color=HIGHLIGHT_FILL, fill_type="solid")
    
    thin_border_side = Side(border_style="thin", color=BORDER_COLOR)
    double_border_side = Side(border_style="double", color="000000")
    
    cell_border = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
    summary_border = Border(top=thin_border_side, bottom=double_border_side)
    
    align_center = Alignment(horizontal="center", vertical="center")
    align_left = Alignment(horizontal="left", vertical="center")
    align_right = Alignment(horizontal="right", vertical="center")
    
    # -------------------------------------------------------------------------
    # SHEET 1: EXECUTIVE DASHBOARD
    # -------------------------------------------------------------------------
    ws_dash = wb.active
    ws_dash.title = "Executive Dashboard"
    ws_dash.views.sheetView[0].showGridLines = True
    
    # Title Block
    ws_dash.merge_cells("B2:L3")
    title_cell = ws_dash["B2"]
    title_cell.value = "EMPLOYEE ATTRITION & TURNOVER DASHBOARD"
    title_cell.font = title_font
    title_cell.fill = fill_header
    title_cell.alignment = align_center
    
    ws_dash.row_dimensions[2].height = 20
    ws_dash.row_dimensions[3].height = 20
    
    # Section: Key Performance Indicators
    ws_dash["B5"] = "KEY PERFORMANCE INDICATORS (KPIs)"
    ws_dash["B5"].font = section_font
    
    # KPI 1: Headcount (B6:C7)
    ws_dash.merge_cells("B6:C6")
    ws_dash.merge_cells("B7:C7")
    ws_dash["B6"] = "TOTAL EMPLOYEES"
    ws_dash["B6"].font = kpi_label_font
    ws_dash["B6"].alignment = align_center
    ws_dash["B6"].fill = fill_kpi
    
    ws_dash["B7"] = analysis_results["overall"]["total_employees"]
    ws_dash["B7"].font = kpi_val_font
    ws_dash["B7"].alignment = align_center
    ws_dash["B7"].fill = fill_kpi
    ws_dash["B7"].number_format = "#,##0"
    
    # KPI 2: Attrition Rate (E6:F7)
    ws_dash.merge_cells("E6:F6")
    ws_dash.merge_cells("E7:F7")
    ws_dash["E6"] = "ATTRITION RATE"
    ws_dash["E6"].font = kpi_label_font
    ws_dash["E6"].alignment = align_center
    ws_dash["E6"].fill = fill_kpi
    
    ws_dash["E7"] = analysis_results["overall"]["attrition_rate_pct"] / 100
    ws_dash["E7"].font = kpi_val_font
    ws_dash["E7"].alignment = align_center
    ws_dash["E7"].fill = fill_kpi
    ws_dash["E7"].number_format = "0.0%"
    
    # KPI 3: Overtime Rate (H6:I7)
    ws_dash.merge_cells("H6:I6")
    ws_dash.merge_cells("H7:I7")
    ws_dash["H6"] = "OVERTIME ENGAGEMENT"
    ws_dash["H6"].font = kpi_label_font
    ws_dash["H6"].alignment = align_center
    ws_dash["H6"].fill = fill_kpi
    
    ws_dash["H7"] = analysis_results["overall"]["overtime_pct"] / 100
    ws_dash["H7"].font = kpi_val_font
    ws_dash["H7"].alignment = align_center
    ws_dash["H7"].fill = fill_kpi
    ws_dash["H7"].number_format = "0.0%"
    
    # KPI 4: Job Satisfaction (K6:L7)
    ws_dash.merge_cells("K6:L6")
    ws_dash.merge_cells("K7:L7")
    ws_dash["K6"] = "AVG JOB SATISFACTION"
    ws_dash["K6"].font = kpi_label_font
    ws_dash["K6"].alignment = align_center
    ws_dash["K6"].fill = fill_kpi
    
    ws_dash["K7"] = analysis_results["overall"]["average_satisfaction"]
    ws_dash["K7"].font = kpi_val_font
    ws_dash["K7"].alignment = align_center
    ws_dash["K7"].fill = fill_kpi
    ws_dash["K7"].number_format = "0.00"
    
    # Apply borders to KPI blocks
    for start_col, end_col in [("B", "C"), ("E", "F"), ("H", "I"), ("K", "L")]:
        for row in [6, 7]:
            for col_char in [start_col, end_col]:
                ws_dash[f"{col_char}{row}"].border = cell_border
                
    ws_dash.row_dimensions[6].height = 18
    ws_dash.row_dimensions[7].height = 25
    
    # Section: Key Segment Analyses (Row 9)
    ws_dash["B9"] = "ATTRITION BY DEPARTMENT"
    ws_dash["B9"].font = section_font
    
    ws_dash["H9"] = "OVERTIME ATTRITION PROFILE"
    ws_dash["H9"].font = section_font
    
    # Table 1: Attrition by Department Headers (Row 10)
    dept_headers = ["Department", "Headcount", "Retained", "Attrited", "Attrition %"]
    for col_idx, text in enumerate(dept_headers, start=2): # Col B to F
        cell = ws_dash.cell(row=10, column=col_idx)
        cell.value = text
        cell.font = header_font
        cell.fill = fill_header
        cell.alignment = align_center if col_idx > 2 else align_left
        cell.border = cell_border
    ws_dash.row_dimensions[10].height = 22
    
    # Table 1: Populate Department Data
    row_idx = 11
    for item in analysis_results["by_department"]:
        vals = [item["Department"], item["Total"], item["Attrition_No"], item["Attrition_Yes"], item["Attrition_Rate_Pct"]/100]
        for col_idx, val in enumerate(vals, start=2):
            cell = ws_dash.cell(row=row_idx, column=col_idx)
            cell.value = val
            cell.font = data_font
            cell.border = cell_border
            cell.alignment = align_right if col_idx > 2 else align_left
            if col_idx == 6:
                cell.number_format = "0.0%"
                # Highlight if attrition > 18%
                if item["Attrition_Rate_Pct"] > 18.0:
                    cell.fill = fill_alert
            elif col_idx in [3, 4, 5]:
                cell.number_format = "#,##0"
                
        ws_dash.row_dimensions[row_idx].height = 20
        row_idx += 1
        
    # Department Summary Row
    ws_dash.cell(row=row_idx, column=2, value="Total").font = bold_data_font
    ws_dash.cell(row=row_idx, column=2).alignment = align_left
    ws_dash.cell(row=row_idx, column=2).border = summary_border
    
    ws_dash.cell(row=row_idx, column=3, value=f"=SUM(C11:C{row_idx-1})").font = bold_data_font
    ws_dash.cell(row=row_idx, column=3).number_format = "#,##0"
    ws_dash.cell(row=row_idx, column=3).border = summary_border
    
    ws_dash.cell(row=row_idx, column=4, value=f"=SUM(D11:D{row_idx-1})").font = bold_data_font
    ws_dash.cell(row=row_idx, column=4).number_format = "#,##0"
    ws_dash.cell(row=row_idx, column=4).border = summary_border
    
    ws_dash.cell(row=row_idx, column=5, value=f"=SUM(E11:E{row_idx-1})").font = bold_data_font
    ws_dash.cell(row=row_idx, column=5).number_format = "#,##0"
    ws_dash.cell(row=row_idx, column=5).border = summary_border
    
    # Combined rate formula
    ws_dash.cell(row=row_idx, column=6, value=f"=E{row_idx}/C{row_idx}").font = bold_data_font
    ws_dash.cell(row=row_idx, column=6).number_format = "0.0%"
    ws_dash.cell(row=row_idx, column=6).border = summary_border
    ws_dash.row_dimensions[row_idx].height = 22
    
    # Table 2: Overtime Attrition Headers (Row 10, Col H to L)
    ot_headers = ["Overtime?", "Headcount", "Retained", "Attrited", "Attrition %"]
    for col_idx, text in enumerate(ot_headers, start=8):
        cell = ws_dash.cell(row=10, column=col_idx)
        cell.value = text
        cell.font = header_font
        cell.fill = fill_header
        cell.alignment = align_center if col_idx > 8 else align_left
        cell.border = cell_border
        
    # Table 2: Populate Overtime Data
    ot_row_idx = 11
    for item in analysis_results["by_overtime"]:
        vals = [item["OverTime"], item["Total"], item["Attrition_No"], item["Attrition_Yes"], item["Attrition_Rate_Pct"]/100]
        for col_idx, val in enumerate(vals, start=8):
            cell = ws_dash.cell(row=ot_row_idx, column=col_idx)
            cell.value = val
            cell.font = data_font
            cell.border = cell_border
            cell.alignment = align_right if col_idx > 8 else align_left
            if col_idx == 12:
                cell.number_format = "0.0%"
                if item["Attrition_Rate_Pct"] > 25.0:
                    cell.fill = fill_alert
            elif col_idx in [9, 10, 11]:
                cell.number_format = "#,##0"
                
        ws_dash.row_dimensions[ot_row_idx].height = 20
        ot_row_idx += 1
        
    # Overtime Summary Row
    ws_dash.cell(row=ot_row_idx, column=8, value="Total").font = bold_data_font
    ws_dash.cell(row=ot_row_idx, column=8).alignment = align_left
    ws_dash.cell(row=ot_row_idx, column=8).border = summary_border
    
    ws_dash.cell(row=ot_row_idx, column=9, value=f"=SUM(I11:I{ot_row_idx-1})").font = bold_data_font
    ws_dash.cell(row=ot_row_idx, column=9).number_format = "#,##0"
    ws_dash.cell(row=ot_row_idx, column=9).border = summary_border
    
    ws_dash.cell(row=ot_row_idx, column=10, value=f"=SUM(J11:J{ot_row_idx-1})").font = bold_data_font
    ws_dash.cell(row=ot_row_idx, column=10).number_format = "#,##0"
    ws_dash.cell(row=ot_row_idx, column=10).border = summary_border
    
    ws_dash.cell(row=ot_row_idx, column=11, value=f"=SUM(K11:K{ot_row_idx-1})").font = bold_data_font
    ws_dash.cell(row=ot_row_idx, column=11).number_format = "#,##0"
    ws_dash.cell(row=ot_row_idx, column=11).border = summary_border
    
    ws_dash.cell(row=ot_row_idx, column=12, value=f"=K{ot_row_idx}/I{ot_row_idx}").font = bold_data_font
    ws_dash.cell(row=ot_row_idx, column=12).number_format = "0.0%"
    ws_dash.cell(row=ot_row_idx, column=12).border = summary_border
    ws_dash.row_dimensions[ot_row_idx].height = 22
    
    # Section: Executive Insights & Core Takeaways (Row 16)
    insight_start_row = 16
    ws_dash.cell(row=insight_start_row, column=2, value="EXECUTIVE BUSINESS RECOMMENDATIONS").font = section_font
    
    recommendations = [
        ("1. Overtime Mitigation:", "Overtime is the strongest predictor of attrition. Employees working overtime exhibit attrition rates exceeding 30%. HR should audit workloads, establish overtime thresholds, and consider team expansion or project re-scoping where overtime is persistent."),
        ("2. Targeted Compensation Reviews:", "Analysis reveals departed employees had an average Monthly Income approx. 20% lower than retained peers. Prioritize off-cycle salary benchmarking reviews for high-flight-risk roles (e.g. Sales Representatives, Laboratory Technicians)."),
        ("3. Career Development & Promotion Paths:", "Stagnant tenure without promotions increases flight risks. Introduce clear milestone reviews for employees in roles with tenure > 4 years who have not received a promotion."),
        ("4. Department-Specific Interventions (Sales):", "The Sales department shows elevated attrition compared to R&D. Evaluate commission models and leadership culture in Sales to alleviate stress factors.")
    ]
    
    rec_idx = insight_start_row + 1
    for title, desc in recommendations:
        # Bold title in B
        ws_dash.cell(row=rec_idx, column=2, value=title).font = bold_data_font
        ws_dash.cell(row=rec_idx, column=2).alignment = align_left
        
        # Merge desc across C to L
        ws_dash.merge_cells(start_row=rec_idx, start_column=3, end_row=rec_idx, end_column=12)
        desc_cell = ws_dash.cell(row=rec_idx, column=3, value=desc)
        desc_cell.font = data_font
        desc_cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        
        ws_dash.row_dimensions[rec_idx].height = 35
        rec_idx += 1
        
    # Manual adjust column widths for Dashboard
    ws_dash.column_dimensions["A"].width = 3
    ws_dash.column_dimensions["B"].width = 24
    ws_dash.column_dimensions["C"].width = 14
    ws_dash.column_dimensions["D"].width = 12
    ws_dash.column_dimensions["E"].width = 12
    ws_dash.column_dimensions["F"].width = 14
    ws_dash.column_dimensions["G"].width = 4
    ws_dash.column_dimensions["H"].width = 16
    ws_dash.column_dimensions["I"].width = 14
    ws_dash.column_dimensions["J"].width = 12
    ws_dash.column_dimensions["K"].width = 12
    ws_dash.column_dimensions["L"].width = 14
    
    # -------------------------------------------------------------------------
    # SHEET 2: DETAILED SEGMENT BREAKDOWN
    # -------------------------------------------------------------------------
    ws_details = wb.create_sheet(title="Satisfaction & WLB Breakdown")
    ws_details.views.sheetView[0].showGridLines = True
    
    ws_details["B2"] = "DETAILED SATISFACTION PROFILE ANALYSIS"
    ws_details["B2"].font = section_font
    
    # Table 3: Job Satisfaction vs Attrition Headers
    ws_details["B4"] = "Job Satisfaction vs Attrition Rate"
    ws_details["B4"].font = Font(name=font_family, size=11, bold=True, color="1B365D")
    
    headers_js = ["Satisfaction Level", "Total Employees", "Retained", "Attrited", "Attrition Rate"]
    for col_idx, text in enumerate(headers_js, start=2):
        cell = ws_details.cell(row=5, column=col_idx, value=text)
        cell.font = header_font
        cell.fill = fill_header
        cell.alignment = align_center if col_idx > 2 else align_left
        cell.border = cell_border
        
    js_labels = {1: "1 - Low", 2: "2 - Medium", 3: "3 - High", 4: "4 - Very High"}
    row_idx = 6
    for item in analysis_results["by_satisfaction"]:
        lvl = item["JobSatisfaction"]
        vals = [js_labels.get(lvl, str(lvl)), item["Total"], item["Attrition_No"], item["Attrition_Yes"], item["Attrition_Rate_Pct"]/100]
        for col_idx, val in enumerate(vals, start=2):
            cell = ws_details.cell(row=row_idx, column=col_idx, value=val)
            cell.font = data_font
            cell.border = cell_border
            cell.alignment = align_right if col_idx > 2 else align_left
            if col_idx == 6:
                cell.number_format = "0.0%"
                if item["Attrition_Rate_Pct"] > 20.0:
                    cell.fill = fill_alert
            elif col_idx in [3, 4, 5]:
                cell.number_format = "#,##0"
        row_idx += 1
        
    # Table 4: Work-Life Balance vs Attrition Headers
    ws_details["H4"] = "Work-Life Balance vs Attrition Rate"
    ws_details["H4"].font = Font(name=font_family, size=11, bold=True, color="1B365D")
    
    headers_wlb = ["Balance Level", "Total Employees", "Retained", "Attrited", "Attrition Rate"]
    for col_idx, text in enumerate(headers_wlb, start=8):
        cell = ws_details.cell(row=5, column=col_idx, value=text)
        cell.font = header_font
        cell.fill = fill_header
        cell.alignment = align_center if col_idx > 8 else align_left
        cell.border = cell_border
        
    wlb_labels = {1: "1 - Poor", 2: "2 - Fair", 3: "3 - Good", 4: "4 - Excellent"}
    wlb_row_idx = 6
    for item in sorted(analysis_results["by_wlb"], key=lambda x: x["WorkLifeBalance"]):
        lvl = item["WorkLifeBalance"]
        vals = [wlb_labels.get(lvl, str(lvl)), item["Total"], item["Attrition_No"], item["Attrition_Yes"], item["Attrition_Rate_Pct"]/100]
        for col_idx, val in enumerate(vals, start=8):
            cell = ws_details.cell(row=wlb_row_idx, column=col_idx, value=val)
            cell.font = data_font
            cell.border = cell_border
            cell.alignment = align_right if col_idx > 8 else align_left
            if col_idx == 12:
                cell.number_format = "0.0%"
                if item["Attrition_Rate_Pct"] > 25.0:
                    cell.fill = fill_alert
            elif col_idx in [9, 10, 11]:
                cell.number_format = "#,##0"
        wlb_row_idx += 1
        
    # Column Width Auto adjustment for Details
    ws_details.column_dimensions["A"].width = 3
    ws_details.column_dimensions["B"].width = 20
    ws_details.column_dimensions["C"].width = 16
    ws_details.column_dimensions["D"].width = 12
    ws_details.column_dimensions["E"].width = 12
    ws_details.column_dimensions["F"].width = 16
    ws_details.column_dimensions["G"].width = 4
    ws_details.column_dimensions["H"].width = 20
    ws_details.column_dimensions["I"].width = 16
    ws_details.column_dimensions["J"].width = 12
    ws_details.column_dimensions["K"].width = 12
    ws_details.column_dimensions["L"].width = 16
    
    # -------------------------------------------------------------------------
    # SHEET 3: CLEANED EXPORT DATA
    # -------------------------------------------------------------------------
    ws_data = wb.create_sheet(title="Processed Data")
    ws_data.views.sheetView[0].showGridLines = True
    
    # Write headers
    headers = list(df_clean.columns)
    for col_idx, h_name in enumerate(headers, start=1):
        cell = ws_data.cell(row=1, column=col_idx, value=h_name)
        cell.font = header_font
        cell.fill = fill_header
        cell.alignment = align_center
        cell.border = cell_border
        
    # Write data rows
    for r_idx, row in df_clean.iterrows():
        excel_r_idx = r_idx + 2
        ws_data.row_dimensions[excel_r_idx].height = 18
        
        # Apply zebra striping based on index
        use_zebra = (r_idx % 2 == 1)
        row_fill = fill_zebra if use_zebra else None
        
        for c_idx, col_name in enumerate(headers, start=1):
            val = row[col_name]
            
            # Handle float representation or types
            if pd.isnull(val):
                val_to_write = ""
            elif isinstance(val, (int, np.integer)):
                val_to_write = int(val)
            elif isinstance(val, (float, np.floating)):
                val_to_write = float(val)
            else:
                val_to_write = str(val)
                
            cell = ws_data.cell(row=excel_r_idx, column=c_idx, value=val_to_write)
            cell.font = data_font
            cell.border = cell_border
            
            if row_fill:
                cell.fill = row_fill
                
            # Alignments & Formats
            if col_name in ["EmployeeID"]:
                cell.alignment = align_center
            elif col_name in ["Age", "DistanceFromHome", "Education", "JobSatisfaction", 
                            "EnvironmentSatisfaction", "WorkLifeBalance", "YearsAtCompany", 
                            "YearsInCurrentRole", "YearsSinceLastPromotion", "NumCompaniesWorked", 
                            "PerformanceRating"]:
                cell.alignment = align_right
                cell.number_format = "#,##0"
            elif col_name in ["MonthlyIncome"]:
                cell.alignment = align_right
                cell.number_format = "$#,##0.00"
            elif col_name in ["Attrition"]:
                cell.alignment = align_center
                if val == "Yes":
                    cell.font = Font(name=font_family, size=10, bold=True, color="8A0000") # Dark red font
            else:
                cell.alignment = align_left
                
    ws_data.row_dimensions[1].height = 24
    
    # Auto-adjust column widths for Data Sheet
    for col in ws_data.columns:
        max_len = 0
        for cell in col:
            val_str = str(cell.value or "")
            # Pad length calculation for formatted salaries
            if cell.number_format == "$#,##0.00" and isinstance(cell.value, (int, float)):
                val_str = f"${cell.value:,.2f}"
            max_len = max(max_len, len(val_str))
            
        col_letter = get_column_letter(col[0].column)
        ws_data.column_dimensions[col_letter].width = max(max_len + 3, 10)
        
    # Enable autofilters on data sheet
    ws_data.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(df_clean) + 1}"
    
    # Save workbook
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    wb.save(output_path)
    print(f"Excel report successfully generated and saved to: {output_path}")

if __name__ == "__main__":
    # Test script locally with mock values if run independently
    import json
    mock_results = {
        "overall": {"total_employees": 1000, "attrition_rate_pct": 16.5, "average_satisfaction": 2.72, "overtime_pct": 28.2},
        "by_department": [
            {"Department": "Sales", "Total": 270, "Attrition_No": 210, "Attrition_Yes": 60, "Attrition_Rate_Pct": 22.22},
            {"Department": "Research & Development", "Total": 650, "Attrition_No": 560, "Attrition_Yes": 90, "Attrition_Rate_Pct": 13.85},
            {"Department": "Human Resources", "Total": 80, "Attrition_No": 68, "Attrition_Yes": 12, "Attrition_Rate_Pct": 15.00}
        ],
        "by_overtime": [
            {"OverTime": "Yes", "Total": 282, "Attrition_No": 192, "Attrition_Yes": 90, "Attrition_Rate_Pct": 31.91},
            {"OverTime": "No", "Total": 718, "Attrition_No": 646, "Attrition_Yes": 72, "Attrition_Rate_Pct": 10.03}
        ],
        "by_satisfaction": [
            {"JobSatisfaction": 1, "Total": 150, "Attrition_No": 105, "Attrition_Yes": 45, "Attrition_Rate_Pct": 30.00},
            {"JobSatisfaction": 2, "Total": 200, "Attrition_No": 165, "Attrition_Yes": 35, "Attrition_Rate_Pct": 17.50},
            {"JobSatisfaction": 3, "Total": 400, "Attrition_No": 350, "Attrition_Yes": 50, "Attrition_Rate_Pct": 12.50},
            {"JobSatisfaction": 4, "Total": 250, "Attrition_No": 218, "Attrition_Yes": 32, "Attrition_Rate_Pct": 12.80}
        ],
        "by_wlb": [
            {"WorkLifeBalance": 1, "Total": 100, "Attrition_No": 60, "Attrition_Yes": 40, "Attrition_Rate_Pct": 40.00},
            {"WorkLifeBalance": 2, "Total": 250, "Attrition_No": 210, "Attrition_Yes": 40, "Attrition_Rate_Pct": 16.00},
            {"WorkLifeBalance": 3, "Total": 500, "Attrition_No": 440, "Attrition_Yes": 60, "Attrition_Rate_Pct": 12.00},
            {"WorkLifeBalance": 4, "Total": 150, "Attrition_No": 128, "Attrition_Yes": 22, "Attrition_Rate_Pct": 14.67}
        ]
    }
    
    clean_path = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "employee_attrition_clean.csv")
    out_xlsx = os.path.join(os.path.dirname(__file__), "..", "reports", "employee_attrition_analysis_report.xlsx")
    
    # Just run generator and preprocessor if clean file is missing so mock run works
    if not os.path.exists(clean_path):
        from generate_data import generate_attrition_dataset
        from data_preprocessor import preprocess_data
        raw_path = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "employee_attrition_raw.csv")
        generate_attrition_dataset(raw_path)
        preprocess_data(raw_path, clean_path)
        
    create_excel_report(mock_results, clean_path, out_xlsx)
