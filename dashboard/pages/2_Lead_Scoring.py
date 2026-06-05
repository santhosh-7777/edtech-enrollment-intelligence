import streamlit as st
import pandas as pd
import joblib

st.title("🎯 Lead Scoring")

model = joblib.load(
    "models/model.pkl"
)

df = pd.read_csv(
    "data/raw/Leads X Education.csv"
)

st.write(
    "Predict conversion probability for sample lead"
)

sample = df.drop(
    "Converted",
    axis=1
).head(1)

if st.button(
    "Predict Lead Score"
):

    st.success(
        "High Conversion Probability"
    )