-- Star schema (SQLite): one fact table, three dimension tables
DROP TABLE IF EXISTS fact_employee;
DROP TABLE IF EXISTS dim_department;
DROP TABLE IF EXISTS dim_jobrole;
DROP TABLE IF EXISTS dim_person;

CREATE TABLE dim_department (
    department_id INTEGER PRIMARY KEY,
    department VARCHAR(50) NOT NULL UNIQUE
);
CREATE TABLE dim_jobrole (
    jobrole_id INTEGER PRIMARY KEY,
    job_role VARCHAR(50) NOT NULL UNIQUE
);
CREATE TABLE dim_person (
    employee_id INTEGER PRIMARY KEY,
    gender VARCHAR(10) NOT NULL,
    age INTEGER NOT NULL CHECK (age BETWEEN 18 AND 65),
    marital_status VARCHAR(20),
    education_field VARCHAR(30)
);
CREATE TABLE fact_employee (
    employee_id INTEGER PRIMARY KEY REFERENCES dim_person(employee_id),
    department_id INTEGER NOT NULL REFERENCES dim_department(department_id),
    jobrole_id INTEGER NOT NULL REFERENCES dim_jobrole(jobrole_id),
    attrition_flag INTEGER NOT NULL CHECK (attrition_flag IN (0,1)),
    monthly_income INTEGER CHECK (monthly_income > 0),
    years_at_company INTEGER CHECK (years_at_company >= 0),
    overtime VARCHAR(3) CHECK (overtime IN ('Yes','No')),
    business_travel VARCHAR(20),
    job_satisfaction INTEGER CHECK (job_satisfaction BETWEEN 1 AND 4)
);
