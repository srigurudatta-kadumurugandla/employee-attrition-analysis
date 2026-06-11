"""
eda_analyzer.py
---------------
Performs exploratory data analysis (EDA) on the cleaned HR attrition dataset.
Computes key performance metrics, group statistics, and correlations to isolate
drivers of employee turnover. Outputs structured statistics for reports and logs.
"""

import os
import pandas as pd
import numpy as np

def run_eda(clean_csv_path):
    """
    Analyzes the processed employee attrition dataset.
    Returns a dictionary of structured statistics.
    """
    print(f"Loading cleaned dataset for analysis from: {clean_csv_path}")
    if not os.path.exists(clean_csv_path):
        raise FileNotFoundError(f"Processed data file not found at {clean_csv_path}. Please run preprocessing first.")
        
    df = pd.read_csv(clean_csv_path)
    
    # 1. Overall Attrition Rates
    total_employees = len(df)
    attrition_counts = df['Attrition'].value_counts()
    attrition_yes = int(attrition_counts.get('Yes', 0))
    attrition_no = int(attrition_counts.get('No', 0))
    overall_attrition_rate = (attrition_yes / total_employees) * 100
    
    print(f"Overall Analysis Results:")
    print(f"  - Total Headcount: {total_employees}")
    print(f"  - Attritions: {attrition_yes} (Attrition Rate: {overall_attrition_rate:.2f}%)")
    print(f"  - Retained: {attrition_no}")
    
    # Helper function to compute attrition rates by group
    def get_attrition_rate_by_col(df, group_col):
        grouped = df.groupby(group_col).agg(
            Total=('EmployeeID', 'count'),
            Attrition_Yes=('Attrition', lambda x: (x == 'Yes').sum()),
            Attrition_No=('Attrition', lambda x: (x == 'No').sum())
        )
        grouped['Attrition_Rate_Pct'] = (grouped['Attrition_Yes'] / grouped['Total']) * 100
        grouped = grouped.round(2).reset_index()
        return grouped

    # 2. Attrition by Department
    dept_stats = get_attrition_rate_by_col(df, 'Department')
    print("\nAttrition by Department:")
    print(dept_stats.to_string(index=False))
    
    # 3. Attrition by Job Role
    role_stats = get_attrition_rate_by_col(df, 'JobRole')
    
    # 4. Attrition by Overtime
    ot_stats = get_attrition_rate_by_col(df, 'OverTime')
    print("\nAttrition by Overtime:")
    print(ot_stats.to_string(index=False))
    
    # 5. Attrition by Job Satisfaction & Work-Life Balance
    satisfaction_stats = get_attrition_rate_by_col(df, 'JobSatisfaction')
    wlb_stats = get_attrition_rate_by_col(df, 'WorkLifeBalance')
    env_stats = get_attrition_rate_by_col(df, 'EnvironmentSatisfaction')
    
    # 6. Numeric comparisons: Left vs Stayed
    numeric_cols = ['Age', 'MonthlyIncome', 'DistanceFromHome', 'YearsAtCompany', 
                    'YearsSinceLastPromotion', 'NumCompaniesWorked']
    
    numeric_comparison = {}
    for col in numeric_cols:
        means = df.groupby('Attrition')[col].mean()
        numeric_comparison[col] = {
            "Yes_Mean": round(float(means.get('Yes', 0)), 2),
            "No_Mean": round(float(means.get('No', 0)), 2),
            "Diff_Pct": round(((means.get('Yes', 0) - means.get('No', 0)) / means.get('No', 0)) * 100, 2) if means.get('No', 0) > 0 else 0.0
        }
        
    print("\nNumerical Feature Comparison (Attrition vs Retention):")
    for key, vals in numeric_comparison.items():
        print(f"  - Avg {key}: Left={vals['Yes_Mean']}, Retained={vals['No_Mean']} (Change: {vals['Diff_Pct']:+.2f}%)")
        
    # 7. Correlation Analysis (Numeric columns with encoded Attrition)
    df_encoded = df.copy()
    df_encoded['Attrition_Numeric'] = df_encoded['Attrition'].apply(lambda x: 1 if x == 'Yes' else 0)
    df_encoded['OverTime_Numeric'] = df_encoded['OverTime'].apply(lambda x: 1 if x == 'Yes' else 0)
    
    numeric_vars = ['Age', 'DistanceFromHome', 'Education', 'JobSatisfaction', 
                    'EnvironmentSatisfaction', 'WorkLifeBalance', 'MonthlyIncome', 
                    'YearsAtCompany', 'YearsInCurrentRole', 'YearsSinceLastPromotion', 
                    'NumCompaniesWorked', 'PerformanceRating', 'OverTime_Numeric', 
                    'Attrition_Numeric']
    
    corr_matrix = df_encoded[numeric_vars].corr()
    attrition_corr = corr_matrix['Attrition_Numeric'].sort_values(ascending=False).round(4).to_dict()
    
    print("\nCorrelation with Attrition (Top Positive & Negative):")
    for var, corr in attrition_corr.items():
        if var != 'Attrition_Numeric':
            print(f"  - {var}: {corr:+.4f}")
            
    # Combine all stats into a single results payload
    analysis_results = {
        "overall": {
            "total_employees": total_employees,
            "attrition_yes": attrition_yes,
            "attrition_no": attrition_no,
            "attrition_rate_pct": round(overall_attrition_rate, 2),
            "average_satisfaction": round(float(df['JobSatisfaction'].mean()), 2),
            "overtime_pct": round(float((df['OverTime'] == 'Yes').sum() / total_employees * 100), 2)
        },
        "by_department": dept_stats.to_dict(orient='records'),
        "by_job_role": role_stats.to_dict(orient='records'),
        "by_overtime": ot_stats.to_dict(orient='records'),
        "by_satisfaction": satisfaction_stats.to_dict(orient='records'),
        "by_wlb": wlb_stats.to_dict(orient='records'),
        "by_env": env_stats.to_dict(orient='records'),
        "numeric_comparison": numeric_comparison,
        "correlations": attrition_corr
    }
    
    return analysis_results

if __name__ == "__main__":
    clean_path = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "employee_attrition_clean.csv")
    run_eda(clean_path)
