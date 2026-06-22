
import pandas as pd
import streamlit as st

st.title("Dashboard Data Mining Defect Manufaktur")

df = pd.read_csv("dataset_defect_manufaktur.csv")

st.subheader("Data")
st.dataframe(df)

st.subheader("Statistik")
st.write(df.describe())

st.subheader("Filter Mesin")
mesin = st.selectbox("Pilih Mesin", ["Semua"] + list(df["Mesin"].unique()))
if mesin != "Semua":
    df = df[df["Mesin"] == mesin]

st.bar_chart(df.groupby("Jenis_Defect")["Qty_Defect"].sum())
