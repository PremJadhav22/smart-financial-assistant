import streamlit as st
from src.data_loader import load_data

df = load_data()

st.title(" Executive Overview")

total_customers = len(df)

avg_age = df["Age"].mean()

avg_credit = df["CreditAmount"].mean()

risk_rate = (
    (df["Risk"] == "bad").mean() * 100
)

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "Customers",
    total_customers
)

col2.metric(
    "Average Age",
    round(avg_age,1)
)

col3.metric(
    "Average Credit",
    round(avg_credit,0)
)

col4.metric(
    "Default Rate %",
    round(risk_rate,1)
)

st.subheader("Sample Records")

st.dataframe(df.head())