# Employee Attrition Analysis

## Problem
Employees leaving a company costs time and money. This project finds which groups of employees leave the most, so HR knows where to pay attention.

## Key results
- 237 of 1,470 employees left (attrition rate 16.12%)
- Sales department: 20.63%, Human Resources: 19.05%, R&D: 13.84%
- Highest job role: Sales Representative (39.76%)
- First 0-2 years at the company: 29.82%
- Monthly income below 3000: 28.61%
- With overtime: 30.53%, without overtime: 10.44%

## Tools
Python (pandas, matplotlib), SQL (SQLite), Excel, Power BI

## Folder structure
```
employee_attrition/
├── data/
│   ├── raw/          original CSV
│   └── clean/        cleaned CSVs and database
├── src/              clean.py, load_sql.py, analysis.py
├── sql/              schema.sql, schema_oracle.sql, queries.sql
├── tests/            test_pipeline.py
├── reports/          results, charts, manual check
├── app/              streamlit application
└── attrition_dashboard.pbix
```

## How to run
1. Install the libraries: `pip install pandas matplotlib`
2. Clean the data: `python src/clean.py`
3. Load the database and run the queries: `python src/load_sql.py`
4. Make the KPIs and charts: `python src/analysis.py`
5. Run the tests: `python tests/test_pipeline.py`

Then open `attrition_dashboard.pbix` in Power BI Desktop.

## Data source
[IBM HR Analytics Employee Attrition & Performance](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset) on Kaggle. It is fictional data created by IBM data scientists.

## Assumptions and limitations
- Tenure groups: 0-2, 3-5, 6-10 and 11+ years
- Salary bands: below 3000, 3000-5999, 6000-9999, 10000+
- The data has no dates or regions, so there is no monthly or regional analysis
- The results show links, not proof of cause
- The Oracle script has not been run

## AI usage
I used an AI assistant (Claude) to help plan the project, write the code and draft the documents. I ran the project on my computer, built the Power BI dashboard and did the manual check in Excel.

## Author
Adarsh Kumar, CSE-11, ABES Engineering College