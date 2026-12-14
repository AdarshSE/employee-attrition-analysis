# Simple tests. Run from the project folder:  python tests/test_pipeline.py
import sqlite3
import pandas as pd

df = pd.read_csv("data/clean/hr_clean.csv")
con = sqlite3.connect("data/clean/hr.db")
results = []

def check(name, passed):
    results.append({"test": name, "result": "PASS" if passed else "FAIL"})
    print(results[-1]["result"], "-", name)

def rate_by_department(data):
    data = data.dropna(subset=["YearsAtCompany"])
    return data.groupby("Department")["AttritionFlag"].mean() * 100

check("No duplicate employee IDs", not df["EmployeeNumber"].duplicated().any())
check("No missing values", not df.isna().any().any())
check("Age is between 18 and 65", df["Age"].between(18, 65).all())
sql_left = pd.read_sql("SELECT SUM(attrition_flag) AS n FROM fact_employee", con)["n"][0]
check("Python total equals SQL total", sql_left == df["AttritionFlag"].sum())
orphans = pd.read_sql("""SELECT COUNT(*) AS n FROM fact_employee f
    LEFT JOIN dim_department d ON d.department_id = f.department_id
    LEFT JOIN dim_jobrole j ON j.jobrole_id = f.jobrole_id
    LEFT JOIN dim_person p ON p.employee_id = f.employee_id
    WHERE d.department_id IS NULL OR j.jobrole_id IS NULL OR p.employee_id IS NULL""", con)["n"][0]
check("Every fact row has matching dimension rows", orphans == 0)

# edge cases, on made-up rows only (the real data is not changed)
dummy = pd.DataFrame({"Department": ["A", "A", "B"], "YearsAtCompany": [2, None, 4],
                      "AttritionFlag": [0, 1, 1]})
rates = rate_by_department(dummy)
check("Row with missing tenure is left out without error", rates["A"] == 0)
check("Department with a single employee gives a valid rate", rates["B"] == 100)

pd.DataFrame(results).to_csv("reports/test_results.csv", index=False)
