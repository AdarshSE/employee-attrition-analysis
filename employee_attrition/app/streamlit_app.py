# Employee Attrition dashboard
# Run from the project folder:  streamlit run app/streamlit_app.py
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Employee Attrition Dashboard", layout="wide")

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "clean" / "hr_clean.csv"
TENURE_ORDER = ["0-2 years", "3-5 years", "6-10 years", "11+ years"]


@st.cache_data
def load_data():
    return pd.read_csv(DATA_FILE)


df = load_data()

st.title("Employee Attrition Dashboard")

# sidebar filters
st.sidebar.header("Filters")
departments = st.sidebar.multiselect("Department", sorted(df["Department"].unique()),
                                     default=sorted(df["Department"].unique()))
genders = st.sidebar.multiselect("Gender", sorted(df["Gender"].unique()),
                                 default=sorted(df["Gender"].unique()))
overtime = st.sidebar.multiselect("Overtime", sorted(df["OverTime"].unique()),
                                  default=sorted(df["OverTime"].unique()))

data = df[df["Department"].isin(departments) & df["Gender"].isin(genders)
          & df["OverTime"].isin(overtime)]

if data.empty:
    st.warning("No employees match these filters. Please select at least one option in each filter.")
    st.stop()

# 4 KPI tiles
total = len(data)
left = int(data["AttritionFlag"].sum())
c1, c2, c3, c4 = st.columns(4)
c1.metric("Employees", f"{total:,}")
c2.metric("Employees who left", f"{left:,}")
c3.metric("Attrition rate", f"{left / total * 100:.2f}%")
c4.metric("Average monthly income", f"{data['MonthlyIncome'].mean():,.0f}")


def rate_by(column, order=None):
    rate = data.groupby(column)["AttritionFlag"].mean() * 100
    if order:
        return rate.reindex([o for o in order if o in rate.index])
    return rate.sort_values(ascending=False)


def bar_chart(rate, title, xlabel, horizontal=False):
    fig, ax = plt.subplots(figsize=(6, 4))
    if horizontal:
        ax.barh(rate.index[::-1], rate.values[::-1], color="#1f4e79")
        ax.set_xlabel("Attrition rate (%)")
        ax.set_ylabel(xlabel)
    else:
        ax.bar(rate.index, rate.values, color="#1f4e79")
        ax.set_ylabel("Attrition rate (%)")
        ax.set_xlabel(xlabel)
        plt.setp(ax.get_xticklabels(), rotation=20, ha="right")
    ax.set_title(title)
    fig.tight_layout()
    return fig


# 3 charts
left_col, right_col = st.columns(2)
with left_col:
    st.pyplot(bar_chart(rate_by("Department"), "Attrition by department", "Department"))
    st.pyplot(bar_chart(rate_by("TenureGroup", TENURE_ORDER), "Attrition by tenure", "Years at company"))
with right_col:
    st.pyplot(bar_chart(rate_by("JobRole"), "Attrition by job role", "Job role", horizontal=True))

st.caption("Data source: IBM HR Analytics Employee Attrition & Performance dataset (Kaggle). "
           "The data is fictional. Cleaned with src/clean.py.")
