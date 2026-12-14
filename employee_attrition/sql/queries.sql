-- Q1 overall attrition rate
SELECT COUNT(*) AS employees, SUM(attrition_flag) AS left_count,
       ROUND(100.0 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_pct
FROM fact_employee;

-- Q2 attrition by department
SELECT d.department, COUNT(*) AS employees, SUM(f.attrition_flag) AS left_count,
       ROUND(100.0 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_pct
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
GROUP BY d.department
ORDER BY attrition_pct DESC;

-- Q3 attrition by job role
SELECT j.job_role, COUNT(*) AS employees, SUM(f.attrition_flag) AS left_count,
       ROUND(100.0 * SUM(f.attrition_flag) / COUNT(*), 2) AS attrition_pct
FROM fact_employee f
JOIN dim_jobrole j ON j.jobrole_id = f.jobrole_id
GROUP BY j.job_role
ORDER BY attrition_pct DESC;

-- Q4 attrition by tenure group, with change from the previous group (LAG)
SELECT tenure_group, employees, attrition_pct,
       ROUND(attrition_pct - LAG(attrition_pct) OVER (ORDER BY group_order), 2) AS change_from_previous
FROM (
    SELECT CASE WHEN years_at_company <= 2 THEN '0-2 years'
                WHEN years_at_company <= 5 THEN '3-5 years'
                WHEN years_at_company <= 10 THEN '6-10 years'
                ELSE '11+ years' END AS tenure_group,
           MIN(years_at_company) AS group_order,
           COUNT(*) AS employees,
           ROUND(100.0 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_pct
    FROM fact_employee
    GROUP BY CASE WHEN years_at_company <= 2 THEN '0-2 years'
                  WHEN years_at_company <= 5 THEN '3-5 years'
                  WHEN years_at_company <= 10 THEN '6-10 years'
                  ELSE '11+ years' END
) t
ORDER BY group_order;

-- Q5 attrition by salary band
SELECT CASE WHEN monthly_income < 3000 THEN 'Below 3000'
            WHEN monthly_income < 6000 THEN '3000-5999'
            WHEN monthly_income < 10000 THEN '6000-9999'
            ELSE '10000+' END AS salary_band,
       COUNT(*) AS employees,
       ROUND(100.0 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_pct
FROM fact_employee
GROUP BY CASE WHEN monthly_income < 3000 THEN 'Below 3000'
              WHEN monthly_income < 6000 THEN '3000-5999'
              WHEN monthly_income < 10000 THEN '6000-9999'
              ELSE '10000+' END
ORDER BY MIN(monthly_income);

-- Q6 overtime and attrition
SELECT overtime, COUNT(*) AS employees,
       ROUND(100.0 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_pct
FROM fact_employee
GROUP BY overtime;

-- Q7 job satisfaction and attrition
SELECT job_satisfaction, COUNT(*) AS employees,
       ROUND(100.0 * SUM(attrition_flag) / COUNT(*), 2) AS attrition_pct
FROM fact_employee
GROUP BY job_satisfaction
ORDER BY job_satisfaction;
