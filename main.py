"""
main.py
-------
Main orchestrator for the Employee Attrition Analysis System.
Executes the data pipeline sequentially:
1. Simulates HR raw data (if not already present).
2. Cleans and preprocesses data (deduplication, missing values imputation).
3. Performs Exploratory Data Analysis (EDA) and calculates turnover correlations.
4. Generates 5 executive-level charts.
5. Exports analytical summary sheets and clean data to a styled Excel report.
"""

import os
import sys

# Ensure the project root is in the python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(project_root, "src"))

# Import pipeline steps
from generate_data import generate_attrition_dataset
from data_preprocessor import preprocess_data
from eda_analyzer import run_eda
from visualizer import generate_visualizations
from report_exporter import create_excel_report

def main():
    print("==========================================================")
    print("      EMPLOYEE ATTRITION ANALYSIS PIPELINE STARTING       ")
    print("==========================================================\n")
    
    # Define file paths relative to project root
    raw_csv_path = os.path.join(project_root, "data", "raw", "employee_attrition_raw.csv")
    clean_csv_path = os.path.join(project_root, "data", "processed", "employee_attrition_clean.csv")
    figures_dir = os.path.join(project_root, "reports", "figures")
    excel_report_path = os.path.join(project_root, "reports", "employee_attrition_analysis_report.xlsx")
    
    # 1. Dataset Generation (if raw dataset doesn't exist)
    if not os.path.exists(raw_csv_path):
        print("[STEP 1/5] Raw data not found. Simulating synthetic employee records...")
        generate_attrition_dataset(raw_csv_path, num_records=1000)
    else:
        print("[STEP 1/5] Raw data file found. Skipping simulation step.")
        
    # 2. Preprocessing & Data Cleaning
    print("\n[STEP 2/5] Cleaning raw data (handling duplicates, imputing nulls)...")
    clean_meta = preprocess_data(raw_csv_path, clean_csv_path)
    
    # 3. Exploratory Data Analysis (EDA)
    print("\n[STEP 3/5] Executing Exploratory Data Analysis & Statistics...")
    analysis_results = run_eda(clean_csv_path)
    
    # 4. Generate Visualizations
    print("\n[STEP 4/5] Plotting analysis visualizations...")
    generate_visualizations(clean_csv_path, figures_dir)
    
    # 5. Export Report to Excel
    print("\n[STEP 5/5] Exporting styled Excel business report...")
    create_excel_report(analysis_results, clean_csv_path, excel_report_path)
    
    print("\n==========================================================")
    print("             PIPELINE COMPLETED SUCCESSFULLY              ")
    print("==========================================================")
    print("Generated Artifacts:")
    print(f"  1. Clean Data:      {os.path.relpath(clean_csv_path, project_root)}")
    print(f"  2. Report Figures:  {os.path.relpath(figures_dir, project_root)}")
    print(f"  3. Excel Workbook:  {os.path.relpath(excel_report_path, project_root)}")
    print("==========================================================\n")

if __name__ == "__main__":
    main()
