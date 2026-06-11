"""
data_preprocessor.py
--------------------
Cleans and preprocesses the raw employee attrition dataset:
1. Detects and removes duplicate rows.
2. Imputes missing values in:
   - MonthlyIncome (using median grouped by JobRole)
   - WorkLifeBalance (using global mode/median)
   - JobSatisfaction (using global mode/median)
3. Enforces data type assertions and standardizations.
4. Exports the cleaned dataset to data/processed/.
"""

import os
import pandas as pd
import numpy as np

def preprocess_data(raw_csv_path, clean_csv_path):
    """
    Cleans raw employee attrition dataset and saves it to clean_csv_path.
    """
    print(f"Loading raw data from: {raw_csv_path}")
    if not os.path.exists(raw_csv_path):
        raise FileNotFoundError(f"Raw data file not found at {raw_csv_path}. Please run generate_data.py first.")
        
    df = pd.read_csv(raw_csv_path)
    initial_shape = df.shape
    print(f"Initial dataset shape: {initial_shape[0]} rows, {initial_shape[1]} columns")
    
    # 1. Identify and remove duplicate records
    duplicate_count = df.duplicated().sum()
    print(f"Identified duplicate records: {duplicate_count}")
    if duplicate_count > 0:
        df = df.drop_duplicates(keep='first')
        print(f"Duplicates removed. New dataset shape: {df.shape[0]} rows")
        
    # 2. Check for missing values
    missing_summary = df.isnull().sum()
    print("Missing values per column before imputation:")
    for col, count in missing_summary.items():
        if count > 0:
            print(f"  - {col}: {count} missing values ({count/len(df)*100:.2f}%)")
            
    # 3. Impute missing values
    # A. MonthlyIncome: Impute based on JobRole median (more accurate than global median)
    if 'MonthlyIncome' in df.columns and df['MonthlyIncome'].isnull().any():
        print("Imputing missing 'MonthlyIncome' values using the median of each 'JobRole'...")
        # Calculate median income per job role
        role_medians = df.groupby('JobRole')['MonthlyIncome'].median()
        print("Calculated median income by Job Role for imputation:")
        for role, med in role_medians.items():
            print(f"  - {role}: ${med:,.2f}")
            
        # Perform group-based imputation
        df['MonthlyIncome'] = df.apply(
            lambda row: role_medians[row['JobRole']] if pd.isnull(row['MonthlyIncome']) else row['MonthlyIncome'],
            axis=1
        )
        
    # B. WorkLifeBalance (ordinal: 1 to 4): Impute with median (usually 3)
    if 'WorkLifeBalance' in df.columns and df['WorkLifeBalance'].isnull().any():
        wlb_median = df['WorkLifeBalance'].median()
        print(f"Imputing missing 'WorkLifeBalance' values with global median: {wlb_median}")
        df['WorkLifeBalance'] = df['WorkLifeBalance'].fillna(wlb_median)
        
    # C. JobSatisfaction (ordinal: 1 to 4): Impute with median (usually 3)
    if 'JobSatisfaction' in df.columns and df['JobSatisfaction'].isnull().any():
        satisfaction_median = df['JobSatisfaction'].median()
        print(f"Imputing missing 'JobSatisfaction' values with global median: {satisfaction_median}")
        df['JobSatisfaction'] = df['JobSatisfaction'].fillna(satisfaction_median)
        
    # 4. Enforce data types and format adjustments
    print("Enforcing appropriate data types...")
    # Convert satisfaction scores and ratings to integers
    int_cols = ['Age', 'DistanceFromHome', 'Education', 'JobSatisfaction', 
                'EnvironmentSatisfaction', 'WorkLifeBalance', 'YearsAtCompany', 
                'YearsInCurrentRole', 'YearsSinceLastPromotion', 'NumCompaniesWorked', 
                'PerformanceRating']
    
    for col in int_cols:
        if col in df.columns:
            df[col] = df[col].astype(int)
            
    # Standardize MonthlyIncome rounding
    if 'MonthlyIncome' in df.columns:
        df['MonthlyIncome'] = df['MonthlyIncome'].round(2)
        
    # Ensure there are no more missing values
    remaining_nulls = df.isnull().sum().sum()
    print(f"Data cleaning completed. Remaining missing values: {remaining_nulls}")
    
    # Save processed file
    os.makedirs(os.path.dirname(clean_csv_path), exist_ok=True)
    df.to_csv(clean_csv_path, index=False)
    print(f"Cleaned dataset successfully saved to: {clean_csv_path}")
    print(f"Final dataset shape: {df.shape[0]} rows, {df.shape[1]} columns")
    
    # Return some metadata for orchestrator
    return {
        "initial_rows": initial_shape[0],
        "final_rows": df.shape[0],
        "duplicates_removed": duplicate_count,
        "nulls_handled": initial_shape[0] - duplicate_count - df.shape[0] # wait, this is just for verification
    }

if __name__ == "__main__":
    raw_path = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "employee_attrition_raw.csv")
    clean_path = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "employee_attrition_clean.csv")
    preprocess_data(raw_path, clean_path)
