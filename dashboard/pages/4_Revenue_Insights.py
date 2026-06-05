import streamlit as st
import pandas as pd

st.title("💰 Revenue Insights")

df = pd.read_csv(
    "data/raw/Leads X Education.csv"
)

converted = df["Converted"].sum()

estimated_course_fee = 50000

revenue = (
    converted *
    estimated_course_fee
)

st.metric(
    "Estimated Revenue",
    f"₹{revenue:,.0f}"
)

st.metric(
    "Converted Leads",
    converted
)

st.metric(
    "Average Course Fee",
    f"₹{estimated_course_fee:,}"
)