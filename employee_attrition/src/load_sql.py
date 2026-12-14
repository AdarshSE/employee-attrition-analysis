# Loads the cleaned data into SQLite and runs the queries
# Run from the project folder:  python src/load_sql.py
import os
import sqlite3
import pandas as pd

df = pd.read_csv("data/clean/hr_clean.csv")
con = sqlite3.connect("data/clean/hr.db")
con.executescript(open("sql/schema.sql").read())

# give each department and job role an id number
dept = pd.DataFrame({"department": sorted(df["Department"].unique())})
dept.insert(0, "department_id", range(1, len(dept) + 1))
role = pd.DataFrame({"job_role": sorted(df["JobRole"].unique())})
role.insert(0, "jobrole_id", range(1, len(role) + 1))

person = df[["EmployeeNumber", "Gender", "Age", "MaritalStatus", "EducationField"]].copy()
person.columns = ["employee_id", "gender", "age", "marital_status", "education_field"]

fact = df.merge(dept, left_on="Department", right_on="department")
fact = fact.merge(role, left_on="JobRole", right_on="job_role")
fact = fact[["EmployeeNumber", "department_id", "jobrole_id", "AttritionFlag", "MonthlyIncome",
             "YearsAtCompany", "OverTime", "BusinessTravel", "JobSatisfaction"]]
fact.columns = ["employee_id", "department_id", "jobrole_id", "attrition_flag", "monthly_income",
                "years_at_company", "overtime", "business_travel", "job_satisfaction"]

for name, table in [("dim_department", dept), ("dim_jobrole", role),
                    ("dim_person", person), ("fact_employee", fact)]:
    table.to_sql(name, con, if_exists="append", index=False)
    table.to_csv(f"data/clean/{name}.csv", index=False)
    print(name, len(table), "rows")

os.makedirs("reports/sql_results", exist_ok=True)
queries = [q.strip() for q in open("sql/queries.sql").read().split(";") if q.strip()]
for i, q in enumerate(queries, 1):
    result = pd.read_sql(q, con)
    result.to_csv(f"reports/sql_results/q{i}.csv", index=False)
    print(f"\nQ{i}\n", result.to_string(index=False))

con.commit()
con.close()
