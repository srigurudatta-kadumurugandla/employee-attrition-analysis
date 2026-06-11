# Employee Attrition Analysis System

A comprehensive, end-to-end Python data analysis and engineering pipeline designed to identify key drivers of employee turnover (attrition) and deliver actionable, executive-ready business insights. 

This project demonstrates clean coding practices, data cleaning (deduplication, grouped median imputation), exploratory data analysis (EDA), automated visualizations, and a professionally formatted multi-sheet Excel report. It is built to serve as a portfolio project suitable for a Data Analyst or Data Engineer internship interview.

---

## 📁 Project Structure

```text
employee_attrition_analysis/
├── data/
│   ├── raw/
│   │   └── employee_attrition_raw.csv           # Simulated raw data with anomalies
│   └── processed/
│       └── employee_attrition_clean.csv         # Cleaned and validated dataset
├── reports/
│   ├── figures/
│   │   ├── 01_attrition_rate.png                # Overall turnover donut chart
│   │   ├── 02_attrition_by_department.png       # Headcount distributions by department
│   │   ├── 03_attrition_by_overtime.png         # Overtime rate comparative percentages
│   │   ├── 04_income_vs_attrition.png           # Monthly income boxplot distributions
│   │   └── 05_satisfaction_vs_attrition.png     # Job satisfaction/balance rates
│   └── employee_attrition_analysis_report.xlsx  # Styled consulting-grade Excel report
├── src/
│   ├── __init__.py                              # Python package marker
│   ├── generate_data.py                         # Generates synthetic data with anomalies
│   ├── data_preprocessor.py                     # Cleans duplicates and imputes missing values
│   ├── eda_analyzer.py                          # Calculates metrics, aggregations, correlations
│   ├── visualizer.py                            # Exports polished Matplotlib charts
│   └── report_exporter.py                       # Generates styled Excel output using openpyxl
├── main.py                                      # Main orchestrator script
└── requirements.txt                             # Pinned library dependencies
```

---

## ⚙️ How the Pipeline Works

The system operates as a modular, five-stage pipeline orchestrated by [main.py](file:///c:/Users/srigu/projects/python%20projects/New%20folder/main.py):

### 1. Data Simulation (`src/generate_data.py`)
To ensure a fully self-contained environment, this script programmatically models a cohort of 1,000 employees. 
* **Realistic Associations:** Attrition probabilities are computed using a sigmoid flight-risk function mapping factors like age, distance from home, monthly income, promotion stagnation, and overtime.
* **Anomalies Injected:** To showcase data cleaning capabilities, the generator injects **~2% duplicate records** and **~3% missing values** (`NaN`) in key columns like `MonthlyIncome` and `WorkLifeBalance`.

### 2. Preprocessing & Data Cleaning (`src/data_preprocessor.py`)
Prepares the raw data for analysis:
* **Deduplication:** Identifies and drops duplicate rows.
* **Smart Imputation:** 
  * Imputes missing `MonthlyIncome` values using the **median income of that employee's specific Job Role** (e.g. Sales Executive median for a Sales Executive), which is statistically superior to overall global imputation.
  * Imputes ordinal metrics (`WorkLifeBalance` and `JobSatisfaction`) using the global median.
* **Type Enforcement:** Casts satisfaction metrics and periods to integers, and rounds incomes to 2 decimal places.

### 3. Exploratory Data Analysis (`src/eda_analyzer.py`)
Performs descriptive statistical operations on the clean dataset:
* Computes overall turnover rates and group-level attrition percentages (by department, overtime status, job role, etc.).
* Determines correlation coefficients of numeric variables with the attrition outcome.
* Conducts numeric comparisons (e.g., average salary of retained vs. departed employees).

### 4. Professional Visualizations (`src/visualizer.py`)
Generates five custom charts designed with an executive color scheme (Navy for Retention, Coral for Attrition):
1. **Attrition Rate Overview (Donut Chart):** Shows the macro attrition/retention division.
2. **Attrition by Department (Grouped Bar Chart):** Compares absolute employee counts (Retained vs. Attrited) across business departments.
3. **Overtime Impact (Comparative Bar Chart):** Compares relative attrition percentages for employees who work overtime vs. those who don't.
4. **Income vs. Attrition (Box Plot):** Details median income, quartiles, and outliers for stayed vs. left groups.
5. **Satisfaction Subplots (1x2 Grouped Bar Charts):** Side-by-side view highlighting attrition trends across Job Satisfaction and Work-Life Balance levels.

### 5. Excel Report Generation (`src/report_exporter.py`)
Instead of a basic raw table export, this module uses `openpyxl` to build a beautifully formatted spreadsheet:
* **Executive Dashboard Sheet:** Features high-visibility KPI blocks (Total Employees, Attrition Rate, Overtime Rate, Job Satisfaction), formatted numbers, cell borders, and clean typography.
* **Segment Breakdown Sheet:** Summarizes satisfaction breakdowns with conditional formatting (highlighting rows with high attrition in soft-red).
* **Processed Data Sheet:** Full dataset featuring stylized headers, number formatting (currency, commas), auto-filters, and auto-adjusted column widths.

---

## 📈 Core Business Insights & Recommendations

Based on the statistical correlations and aggregated findings of the pipeline, the following attrition drivers were identified:

| Driver | Trend Discovered | Strategic Recommendation |
|:---|:---|:---|
| **Overtime Work** | Employees working Overtime exhibit an attrition rate **exceeding 30%**, compared to only **~10%** for non-overtime staff. Overtime is the strongest single predictor of turnover. | **Mitigate Burnout:** Audit workloads within high-overtime groups. Establish guidelines that flag employees working excessive hours, and consider hiring temporary contractors or splitting roles. |
| **Compensation** | Departed employees had a median monthly income **~20% lower** than those who stayed. Lower income relative to role expectations is a primary flight risk. | **Market Alignment:** Run off-cycle compensation evaluations focusing on high-turnover entry roles (e.g., Sales Representatives and Lab Technicians) to bring them up to market median. |
| **Satisfaction** | Employees reporting low Job Satisfaction (1) or Poor Work-Life Balance (1) have attrition rates of **30% to 40%**, whereas high levels drop attrition to **<13%**. | **Engagement Check-ins:** Equip managers to conduct quarterly "stay interviews" with employees scoring low on internal satisfaction surveys, focusing on role alignment and flexibility. |
| **Department Variance** | Sales departments exhibit higher average attrition rates compared to R&D. | **Sales Culture Audit:** Re-evaluate sales quota distributions, commission structures, and local management practices to ensure supportive leadership. |

---

## 🚀 Getting Started

### Prerequisites
* Python 3.8 or higher installed.

### Setup Instructions
1. **Clone or navigate** to the project folder:
   ```bash
   cd "c:/Users/srigu/projects/python projects/New folder"
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   # Activate on Windows:
   .\venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the analysis pipeline**:
   ```bash
   python main.py
   ```

### Reviewing Results
* Open the **`reports/`** directory.
* Open **`employee_attrition_analysis_report.xlsx`** to view the formatted spreadsheet report.
* Open the **`reports/figures/`** directory to inspect the generated charts.
