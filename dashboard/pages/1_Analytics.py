import streamlit as st
import pandas as pd

st.title("📊 Enrollment Analytics")

df = pd.read_csv("data/raw/Leads X Education.csv")

st.metric("Total Leads", len(df))

converted = df["Converted"].sum()

st.metric("Converted Leads", converted)

conversion_rate = round(
    converted / len(df) * 100,
    2
)

st.metric(
    "Conversion Rate",
    f"{conversion_rate}%"
)

st.subheader("Dataset Preview")

st.dataframe(df.head())

st.subheader("Lead Source Distribution")

st.bar_chart(
    df["Lead Source"].value_counts().head(10)
)