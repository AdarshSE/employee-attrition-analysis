-- Star schema (Oracle): one fact table, three dimension tables
-- To re-run, first drop fact_employee, then the three dim tables

CREATE TABLE dim_department (
    department_id NUMBER PRIMARY KEY,
    department VARCHAR2(50) NOT NULL UNIQUE
);
CREATE TABLE dim_jobrole (
    jobrole_id NUMBER PRIMARY KEY,
    job_role VARCHAR2(50) NOT NULL UNIQUE
);
CREATE TABLE dim_person (
    employee_id NUMBER PRIMARY KEY,
    gender VARCHAR2(10) NOT NULL,
    age NUMBER NOT NULL CHECK (age BETWEEN 18 AND 65),
    marital_status VARCHAR2(20),
    education_field VARCHAR2(30)
);
CREATE TABLE fact_employee (
    employee_id NUMBER PRIMARY KEY REFERENCES dim_person(employee_id),
    department_id NUMBER NOT NULL REFERENCES dim_department(department_id),
    jobrole_id NUMBER NOT NULL REFERENCES dim_jobrole(jobrole_id),
    attrition_flag NUMBER NOT NULL CHECK (attrition_flag IN (0,1)),
    monthly_income NUMBER CHECK (monthly_income > 0),
    years_at_company NUMBER CHECK (years_at_company >= 0),
    overtime VARCHAR2(3) CHECK (overtime IN ('Yes','No')),
    business_travel VARCHAR2(20),
    job_satisfaction NUMBER CHECK (job_satisfaction BETWEEN 1 AND 4)
);
