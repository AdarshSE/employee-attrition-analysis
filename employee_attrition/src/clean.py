# Employee Attrition Analysis - cleaning and first KPIs
# Run from the project folder:  python src/clean.py
import pandas as pd

df = pd.read_csv("data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv")
log = []

def note(issue, rule, rows):
    log.append({"issue": issue, "rule_applied": rule, "rows_affected": int(rows)})

# checks
note("Missing values", "Checked every column", df.isna().any(axis=1).sum())
note("Duplicate rows", "Checked full rows", df.duplicated().sum())
note("Duplicate employee IDs", "EmployeeNumber must be unique", df["EmployeeNumber"].duplicated().sum())
note("Invalid age", "Age must be 18 to 65", (~df["Age"].between(18, 65)).sum())
note("Invalid tenure", "Company years cannot exceed total working years",
     (df["YearsAtCompany"] > df["TotalWorkingYears"]).sum())

# these columns have the same value in every row, so they tell us nothing
constant = ["EmployeeCount", "Over18", "StandardHours"]
note("Constant columns", "Dropped " + ", ".join(constant), len(df))
df = df.drop(columns=constant)

# new columns for analysis
df["AttritionFlag"] = (df["Attrition"] == "Yes").astype(int)
df["TenureGroup"] = pd.cut(df["YearsAtCompany"], [-1, 2, 5, 10, 100],
                           labels=["0-2 years", "3-5 years", "6-10 years", "11+ years"])
df["SalaryBand"] = pd.cut(df["MonthlyIncome"], [0, 2999, 5999, 9999, 10**9],
                          labels=["Below 3000", "3000-5999", "6000-9999", "10000+"])
note("Added columns", "AttritionFlag, TenureGroup, SalaryBand", len(df))

df.to_csv("data/clean/hr_clean.csv", index=False)
pd.DataFrame(log).to_csv("reports/data_quality_log.csv", index=False)

# KPIs
print("Employees:", len(df), " Left:", df["AttritionFlag"].sum(),
      " Attrition %:", round(df["AttritionFlag"].mean() * 100, 2))
tables = []
for col in ["Department", "JobRole", "TenureGroup", "SalaryBand", "OverTime",
            "BusinessTravel", "JobSatisfaction", "Gender"]:
    t = df.groupby(col, observed=True)["AttritionFlag"].agg(employees="count", left="sum")
    t["attrition_pct"] = (t["left"] / t["employees"] * 100).round(2)
    print("\n", t)
    t = t.reset_index().rename(columns={col: "group"})
    t.insert(0, "category", col)
    tables.append(t)
pd.concat(tables).to_csv("reports/attrition_summary.csv", index=False)
