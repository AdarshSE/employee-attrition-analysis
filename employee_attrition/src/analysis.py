# KPIs and charts
# Run from the project folder:  python src/analysis.py
import json
import os
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean/hr_clean.csv")
os.makedirs("reports/charts", exist_ok=True)
left = df[df["AttritionFlag"] == 1]
stayed = df[df["AttritionFlag"] == 0]

kpis = {
    "total_employees": len(df),
    "employees_left": len(left),
    "attrition_rate_pct": round(df["AttritionFlag"].mean() * 100, 2),
    "avg_monthly_income_left": round(float(left["MonthlyIncome"].mean()), 2),
    "avg_monthly_income_stayed": round(float(stayed["MonthlyIncome"].mean()), 2),
    "avg_years_at_company_left": round(float(left["YearsAtCompany"].mean()), 2),
    "avg_years_at_company_stayed": round(float(stayed["YearsAtCompany"].mean()), 2),
}
with open("reports/kpis.json", "w") as f:
    json.dump(kpis, f, indent=2)
print(json.dumps(kpis, indent=2))

# The data has no dates or regions, so tenure is used instead of a monthly trend
# and department instead of region
def chart(column, title, label, filename, order=None, line=False):
    rate = df.groupby(column)["AttritionFlag"].mean() * 100
    rate = rate.reindex(order) if order else rate.sort_values(ascending=False)
    plt.figure(figsize=(9, 5))
    if line:
        plt.plot(rate.index, rate.values, marker="o", color="#1f4e79")
    else:
        plt.bar(rate.index, rate.values, color="#1f4e79")
    for i, v in enumerate(rate.values):
        plt.text(i, v + 0.7, f"{v:.1f}%", ha="center")
    plt.ylim(0, rate.max() + 6)
    plt.title(title)
    plt.xlabel(label)
    plt.ylabel("Attrition rate (%)")
    if len(rate) > 5:
        plt.xticks(rotation=40, ha="right")
    plt.tight_layout()
    plt.savefig("reports/charts/" + filename, dpi=150)
    plt.close()

chart("TenureGroup", "Attrition by tenure", "Years at company", "1_tenure.png",
      order=["0-2 years", "3-5 years", "6-10 years", "11+ years"], line=True)
chart("Department", "Attrition by department", "Department", "2_department.png")
chart("JobRole", "Attrition by job role", "Job role", "3_jobrole.png")
chart("OverTime", "Attrition and overtime", "Works overtime", "4_overtime.png")
print("4 charts saved in reports/charts")
