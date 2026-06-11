"""
generate_data.py
----------------
Generates a realistic synthetic HR employee attrition dataset.
Contains intentional anomalies (missing values, duplicates) to demonstrate
data cleaning and preprocessing pipelines for a Data Analyst role.
"""

import os
import numpy as np
import pandas as pd

def generate_attrition_dataset(output_path, num_records=1000, seed=42):
    """
    Generates a synthetic dataset of employees with attrition factors,
    injecting missing values and duplicates to allow for preprocessing practice.
    """
    np.random.seed(seed)
    
    print(f"Generating synthetic employee attrition dataset ({num_records} records)...")
    
    # Generate baseline characteristics
    employee_ids = [f"EMP{i:04d}" for i in range(1, num_records + 1)]
    
    # Age: Normal distribution between 18 and 60
    ages = np.clip(np.random.normal(37, 9, num_records).astype(int), 18, 60)
    
    # Gender distribution (approx. 58% Male, 42% Female)
    genders = np.random.choice(["Male", "Female"], size=num_records, p=[0.58, 0.42])
    
    # Departments and Job Roles mapping
    departments = np.random.choice(
        ["Research & Development", "Sales", "Human Resources"],
        size=num_records,
        p=[0.65, 0.27, 0.08]
    )
    
    roles_by_dept = {
        "Research & Development": [
            "Research Scientist", "Laboratory Technician", 
            "Manufacturing Director", "Healthcare Representative", 
            "Research Director", "Manager"
        ],
        "Sales": ["Sales Executive", "Sales Representative", "Manager"],
        "Human Resources": ["Human Resources", "Manager"]
    }
    
    # Probabilities of roles within departments
    role_probs = {
        "Research & Development": [0.35, 0.30, 0.15, 0.10, 0.05, 0.05],
        "Sales": [0.65, 0.25, 0.10],
        "Human Resources": [0.80, 0.20]
    }
    
    job_roles = []
    for dept in departments:
        roles = roles_by_dept[dept]
        probs = role_probs[dept]
        role = np.random.choice(roles, p=probs)
        job_roles.append(role)
    
    # Marital Status
    marital_statuses = np.random.choice(["Married", "Single", "Divorced"], size=num_records, p=[0.45, 0.35, 0.20])
    
    # Distance from Home (in miles, 1 to 30)
    distances = np.random.randint(1, 30, size=num_records)
    
    # Education Level (1 to 5)
    education_levels = np.random.choice([1, 2, 3, 4, 5], size=num_records, p=[0.15, 0.20, 0.40, 0.20, 0.05])
    
    # Performance Rating (1 to 4, skewed towards 3 and 4)
    performance_ratings = np.random.choice([2, 3, 4], size=num_records, p=[0.10, 0.75, 0.15])
    
    # Job Satisfaction, Environment Satisfaction, Work-Life Balance (1 to 4)
    job_satisfactions = np.random.choice([1, 2, 3, 4], size=num_records, p=[0.15, 0.20, 0.40, 0.25])
    env_satisfactions = np.random.choice([1, 2, 3, 4], size=num_records, p=[0.18, 0.22, 0.35, 0.25])
    work_life_balances = np.random.choice([1, 2, 3, 4], size=num_records, p=[0.10, 0.25, 0.50, 0.15])
    
    # Overtime (approx. 28% Yes, 72% No)
    overtime_options = np.random.choice(["Yes", "No"], size=num_records, p=[0.28, 0.72])
    
    # Tenure variables
    years_at_company = []
    years_in_role = []
    years_since_promotion = []
    num_companies_worked = []
    
    for age in ages:
        # Maximum working years assuming they started at 18
        max_work_years = max(0, age - 18)
        
        # Estimate number of companies worked
        num_cos = np.random.randint(0, min(9, max_work_years + 1))
        num_companies_worked.append(num_cos)
        
        # Years at this company
        if num_cos == 0:
            years_at = max_work_years
        else:
            years_at = np.random.randint(0, max_work_years + 1)
        years_at_company.append(years_at)
        
        # Years in current role must be <= Years at company
        years_role = np.random.randint(0, years_at + 1) if years_at > 0 else 0
        years_in_role.append(years_role)
        
        # Years since last promotion must be <= Years at company
        years_prom = np.random.randint(0, years_at + 1) if years_at > 0 else 0
        years_since_promotion.append(years_prom)
        
    # Business Travel
    travel_options = np.random.choice(
        ["Travel_Rarely", "Travel_Frequently", "Non-Travel"], 
        size=num_records, 
        p=[0.70, 0.20, 0.10]
    )
    
    # Monthly Income based on Role and tenure
    base_salaries = {
        "Manager": 18000,
        "Research Director": 16000,
        "Healthcare Representative": 8500,
        "Manufacturing Director": 8000,
        "Sales Executive": 7500,
        "Research Scientist": 5000,
        "Human Resources": 4500,
        "Laboratory Technician": 4000,
        "Sales Representative": 3000
    }
    
    monthly_incomes = []
    for role, tenure in zip(job_roles, years_at_company):
        base = base_salaries[role]
        # Salary grows with experience, plus some random noise
        growth = tenure * np.random.randint(150, 300)
        noise = np.random.normal(0, 500)
        income = base + growth + noise
        income = max(1800, income)  # Minimum wage clamp
        monthly_incomes.append(round(income, 2))
        
    monthly_incomes = np.array(monthly_incomes)
    
    # --- Simulate Attrition Label based on probabilistic risk scoring ---
    # Construct risk coefficients
    attrition_probs = []
    for i in range(num_records):
        risk_score = 0.0
        
        # Overtime is a strong driver
        if overtime_options[i] == "Yes":
            risk_score += 1.8
            
        # Satisfaction levels (1 is high risk, 4 is low)
        risk_score += (4 - job_satisfactions[i]) * 0.6
        risk_score += (4 - env_satisfactions[i]) * 0.4
        risk_score += (4 - work_life_balances[i]) * 0.7
        
        # Distance from home
        if distances[i] > 18:
            risk_score += 0.8
        elif distances[i] > 8:
            risk_score += 0.3
            
        # Business travel
        if travel_options[i] == "Travel_Frequently":
            risk_score += 1.0
        elif travel_options[i] == "Non-Travel":
            risk_score -= 0.5
            
        # Age effect (younger employees leave more frequently)
        if ages[i] < 30:
            risk_score += 1.2
        elif ages[i] > 48:
            risk_score -= 0.6
            
        # Income effect (lower income relative to role base creates flight risk)
        role = job_roles[i]
        role_base = base_salaries[role]
        if monthly_incomes[i] < role_base * 0.95:
            risk_score += 1.0
        elif monthly_incomes[i] > role_base * 1.3:
            risk_score -= 0.8
            
        # Promotion stagnation (no promotion in 5+ years for long tenured employees)
        if years_since_promotion[i] >= 5 and years_at_company[i] >= 5:
            risk_score += 0.8
            
        # Transform risk score to probability via sigmoid
        # Centering around 5.0 to get overall attrition rate of ~16%
        prob = 1.0 / (1.0 + np.exp(-(risk_score - 5.0) / 1.0))
        attrition_probs.append(prob)
        
    attrition = []
    for prob in attrition_probs:
        attr = "Yes" if np.random.rand() < prob else "No"
        attrition.append(attr)
        
    # Assemble DataFrame
    df = pd.DataFrame({
        "EmployeeID": employee_ids,
        "Age": ages,
        "Gender": genders,
        "Department": departments,
        "JobRole": job_roles,
        "MaritalStatus": marital_statuses,
        "BusinessTravel": travel_options,
        "DistanceFromHome": distances,
        "Education": education_levels,
        "JobSatisfaction": job_satisfactions,
        "EnvironmentSatisfaction": env_satisfactions,
        "WorkLifeBalance": work_life_balances,
        "OverTime": overtime_options,
        "MonthlyIncome": monthly_incomes,
        "YearsAtCompany": years_at_company,
        "YearsInCurrentRole": years_in_role,
        "YearsSinceLastPromotion": years_since_promotion,
        "NumCompaniesWorked": num_companies_worked,
        "PerformanceRating": performance_ratings,
        "Attrition": attrition
    })
    
    # --- Inject Anomalies (Duplicates and NaNs) ---
    print("Injecting missing values and duplicate records...")
    
    # 1. Duplicates: Duplicate a random selection of 2% of the dataset
    dupe_indices = np.random.choice(df.index, size=int(num_records * 0.02), replace=False)
    dupes = df.loc[dupe_indices].copy()
    # Let's adjust EmployeeID for a few to make it harder (same person, same values, duplicate rows)
    # To keep it straightforward, we will duplicate the exact rows.
    df = pd.concat([df, dupes], ignore_index=True)
    
    # 2. Missing Values: Introduce NaNs (about 3% missingness)
    nan_income_indices = np.random.choice(df.index, size=int(len(df) * 0.03), replace=False)
    df.loc[nan_income_indices, "MonthlyIncome"] = np.nan
    
    nan_wlb_indices = np.random.choice(df.index, size=int(len(df) * 0.025), replace=False)
    df.loc[nan_wlb_indices, "WorkLifeBalance"] = np.nan
    
    nan_satisfaction_indices = np.random.choice(df.index, size=int(len(df) * 0.015), replace=False)
    df.loc[nan_satisfaction_indices, "JobSatisfaction"] = np.nan

    # Create directories if they don't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save raw CSV
    df.to_csv(output_path, index=False)
    print(f"Raw dataset successfully written to: {output_path}")
    print(f"Total rows generated (including duplicates): {len(df)}")
    print(f"Missing values: MonthlyIncome={df['MonthlyIncome'].isna().sum()}, "
          f"WorkLifeBalance={df['WorkLifeBalance'].isna().sum()}, "
          f"JobSatisfaction={df['JobSatisfaction'].isna().sum()}")
    print(f"Duplicate rows count: {df.duplicated().sum()}")

if __name__ == "__main__":
    # Test generation
    raw_path = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "employee_attrition_raw.csv")
    generate_attrition_dataset(raw_path)
