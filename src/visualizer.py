"""
visualizer.py
-------------
Generates high-quality, professional data visualizations for the Employee Attrition
Analysis project. Employs curated palettes (navy, coral, grey) and polished layout
configurations (removed spines, visible grids, labels) suitable for executive reports.
All plots are exported to reports/figures/.
"""

import os
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Set design styles and color constants
PRIMARY_COLOR = "#2C3E50"  # Deep Navy (Retained / Base)
ACCENT_COLOR = "#E74C3C"   # Muted Coral/Red (Attrited)
NEUTRAL_LIGHT = "#F5F6F7"  # Very light grey
MUTED_BLUE = "#3498DB"     # Steel Blue
TEXT_COLOR = "#333333"

def set_plot_aesthetics():
    """Applies modern clean formatting defaults to matplotlib."""
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['text.color'] = TEXT_COLOR
    plt.rcParams['axes.labelcolor'] = TEXT_COLOR
    plt.rcParams['xtick.color'] = TEXT_COLOR
    plt.rcParams['ytick.color'] = TEXT_COLOR
    plt.rcParams['figure.facecolor'] = 'white'
    plt.rcParams['axes.facecolor'] = 'white'

def clean_spines(ax):
    """Removes top and right spines from a matplotlib axis."""
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#CCCCCC')
    ax.spines['bottom'].set_color('#CCCCCC')
    ax.grid(axis='y', linestyle='--', alpha=0.5, zorder=0)

def generate_visualizations(clean_csv_path, output_dir):
    """
    Loads clean data and saves 5 key analytical plots to output_dir.
    """
    print(f"Generating charts using data from: {clean_csv_path}")
    if not os.path.exists(clean_csv_path):
        raise FileNotFoundError(f"Clean CSV not found at {clean_csv_path}")
        
    df = pd.read_csv(clean_csv_path)
    os.makedirs(output_dir, exist_ok=True)
    
    set_plot_aesthetics()
    
    # ----------------- CHART 1: Attrition Rate Donut Chart -----------------
    print("Creating Chart 1: Attrition Rate Donut Chart...")
    fig, ax = plt.subplots(figsize=(6, 5))
    attrition_counts = df['Attrition'].value_counts()
    labels = ['Retained', 'Attrited']
    sizes = [attrition_counts.get('No', 0), attrition_counts.get('Yes', 0)]
    colors = [PRIMARY_COLOR, ACCENT_COLOR]
    
    wedges, texts, autotexts = ax.pie(
        sizes, 
        labels=labels, 
        colors=colors, 
        autopct='%1.1f%%', 
        startangle=90, 
        pctdistance=0.75,
        textprops={'fontsize': 11, 'fontweight': 'bold'},
        wedgeprops=dict(width=0.4, edgecolor='w', linewidth=2)  # width=0.4 makes it a donut
    )
    
    # Format percentages inside wedges
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(12)
        
    ax.set_title("Overall Employee Attrition & Retention", fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    chart1_path = os.path.join(output_dir, "01_attrition_rate.png")
    plt.savefig(chart1_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    # ----------------- CHART 2: Headcount & Attrition Rate by Dept -----------------
    print("Creating Chart 2: Attrition by Department...")
    fig, ax = plt.subplots(figsize=(8, 5))
    
    # Calculate counts
    dept_attr = df.groupby(['Department', 'Attrition']).size().unstack(fill_value=0)
    dept_attr = dept_attr.sort_values(by='Yes', ascending=False)
    
    # Grouped bar chart
    x = np.arange(len(dept_attr))
    width = 0.35
    
    rects1 = ax.bar(x - width/2, dept_attr['No'], width, label='Retained', color=PRIMARY_COLOR, zorder=3)
    rects2 = ax.bar(x + width/2, dept_attr['Yes'], width, label='Attrited', color=ACCENT_COLOR, zorder=3)
    
    # Add values on top of bars
    for rect in rects1 + rects2:
        height = rect.get_height()
        ax.annotate(f'{height}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9, fontweight='semibold')
                    
    ax.set_title("Employee Attrition Distribution by Department", fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("Department", fontsize=11, labelpad=10)
    ax.set_ylabel("Number of Employees", fontsize=11, labelpad=10)
    ax.set_xticks(x)
    ax.set_xticklabels(dept_attr.index)
    ax.legend(frameon=False, loc='upper right')
    clean_spines(ax)
    
    plt.tight_layout()
    chart2_path = os.path.join(output_dir, "02_attrition_by_department.png")
    plt.savefig(chart2_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    # ----------------- CHART 3: Overtime Impact on Attrition -----------------
    print("Creating Chart 3: Overtime Impact on Attrition...")
    fig, ax = plt.subplots(figsize=(7, 5))
    
    ot_attr = df.groupby(['OverTime', 'Attrition']).size().unstack(fill_value=0)
    # Calculate percentages for standardizing comparison
    ot_pct = ot_attr.div(ot_attr.sum(axis=1), axis=0) * 100
    
    x = np.arange(len(ot_pct))
    width = 0.4
    
    rects1 = ax.bar(x - width/2, ot_pct['No'], width, label='Retained %', color=PRIMARY_COLOR, zorder=3)
    rects2 = ax.bar(x + width/2, ot_pct['Yes'], width, label='Attrited %', color=ACCENT_COLOR, zorder=3)
    
    for rect in rects1 + rects2:
        height = rect.get_height()
        ax.annotate(f'{height:.1f}%',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9, fontweight='semibold')
                    
    ax.set_title("Impact of Overtime on Attrition Rate", fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("Required Overtime", fontsize=11, labelpad=10)
    ax.set_ylabel("Percentage of Cohort", fontsize=11, labelpad=10)
    ax.set_xticks(x)
    ax.set_xticklabels(ot_pct.index)
    ax.legend(frameon=False, loc='upper right')
    clean_spines(ax)
    
    plt.tight_layout()
    chart3_path = os.path.join(output_dir, "03_attrition_by_overtime.png")
    plt.savefig(chart3_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    # ----------------- CHART 4: Monthly Income vs Attrition Box Plot -----------------
    print("Creating Chart 4: Income vs Attrition Box Plot...")
    fig, ax = plt.subplots(figsize=(7, 5))
    
    # Prepare data list for boxplot
    income_no = df[df['Attrition'] == 'No']['MonthlyIncome']
    income_yes = df[df['Attrition'] == 'Yes']['MonthlyIncome']
    
    box = ax.boxplot(
        [income_no, income_yes], 
        patch_artist=True, 
        labels=['Retained Employees', 'Attrited Employees'],
        widths=0.5,
        medianprops=dict(color="black", linewidth=1.5),
        flierprops=dict(marker='o', markerfacecolor='#95A5A6', markersize=4, markeredgecolor='none')
    )
    
    # Color boxes
    box['boxes'][0].set_facecolor(PRIMARY_COLOR)
    box['boxes'][0].set_alpha(0.85)
    box['boxes'][1].set_facecolor(ACCENT_COLOR)
    box['boxes'][1].set_alpha(0.85)
    
    # Add summary labels on plot for medians
    med_no = income_no.median()
    med_yes = income_yes.median()
    ax.text(1, med_no + 300, f"Median: ${med_no:,.0f}", ha='center', va='bottom', color=PRIMARY_COLOR, fontweight='bold')
    ax.text(2, med_yes + 300, f"Median: ${med_yes:,.0f}", ha='center', va='bottom', color=ACCENT_COLOR, fontweight='bold')
    
    ax.set_title("Monthly Income Distribution by Attrition Status", fontsize=14, fontweight='bold', pad=15)
    ax.set_ylabel("Monthly Income ($)", fontsize=11, labelpad=10)
    
    # Format y-axis values as currency
    import matplotlib.ticker as ticker
    formatter = ticker.FormatStrFormatter('$%1.0f')
    ax.yaxis.set_major_formatter(formatter)
    
    clean_spines(ax)
    
    plt.tight_layout()
    chart4_path = os.path.join(output_dir, "04_income_vs_attrition.png")
    plt.savefig(chart4_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    # ----------------- CHART 5: Satisfaction & Balance vs Attrition (Subplots) -----------------
    print("Creating Chart 5: Satisfaction & WorkLifeBalance Subplots...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Data 1: Job Satisfaction Attrition Rates
    js_grouped = df.groupby('JobSatisfaction').agg(
        Total=('Attrition', 'count'),
        Attrited=('Attrition', lambda x: (x == 'Yes').sum())
    )
    js_grouped['Rate'] = (js_grouped['Attrited'] / js_grouped['Total']) * 100
    
    ax1.bar(js_grouped.index, js_grouped['Rate'], color=MUTED_BLUE, alpha=0.9, width=0.5, zorder=3)
    for idx, row in js_grouped.iterrows():
        ax1.annotate(f"{row['Rate']:.1f}%",
                    xy=(idx, row['Rate']),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9, fontweight='semibold')
                    
    ax1.set_title("Attrition Rate by Job Satisfaction", fontsize=12, fontweight='bold', pad=10)
    ax1.set_xlabel("Satisfaction Level (1=Low, 4=Very High)", fontsize=10, labelpad=8)
    ax1.set_ylabel("Attrition Rate (%)", fontsize=10, labelpad=8)
    ax1.set_xticks(js_grouped.index)
    clean_spines(ax1)
    
    # Data 2: Work Life Balance Attrition Rates
    wlb_grouped = df.groupby('WorkLifeBalance').agg(
        Total=('Attrition', 'count'),
        Attrited=('Attrition', lambda x: (x == 'Yes').sum())
    )
    wlb_grouped['Rate'] = (wlb_grouped['Attrited'] / wlb_grouped['Total']) * 100
    
    ax2.bar(wlb_grouped.index, wlb_grouped['Rate'], color=PRIMARY_COLOR, alpha=0.9, width=0.5, zorder=3)
    for idx, row in wlb_grouped.iterrows():
        ax2.annotate(f"{row['Rate']:.1f}%",
                    xy=(idx, row['Rate']),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9, fontweight='semibold')
                    
    ax2.set_title("Attrition Rate by Work-Life Balance", fontsize=12, fontweight='bold', pad=10)
    ax2.set_xlabel("Balance Level (1=Poor, 4=Excellent)", fontsize=10, labelpad=8)
    ax2.set_ylabel("Attrition Rate (%)", fontsize=10, labelpad=8)
    ax2.set_xticks(wlb_grouped.index)
    clean_spines(ax2)
    
    plt.suptitle("Impact of Soft Metrics (Satisfaction & Balance) on Turnover", fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    chart5_path = os.path.join(output_dir, "05_satisfaction_vs_attrition.png")
    plt.savefig(chart5_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"All 5 charts successfully generated and saved to: {output_dir}")

if __name__ == "__main__":
    clean_path = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "employee_attrition_clean.csv")
    fig_dir = os.path.join(os.path.dirname(__file__), "..", "reports", "figures")
    generate_visualizations(clean_path, fig_dir)
