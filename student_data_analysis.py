import pandas as pd
import streamlit as st

st.title("Student Performance Analysis")

df = pd.read_csv("student_dataRec.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Datat summary")
st.write(df.describe())

if st.button("Show Dataset"):
    st.dataFrame(df)

min_score = st.slider("Select Minimum Scores", 0, 100, 50)
filtered_df = df["scores"] >= min_score
st.dataframe(filtered_df)
uploaded_file = st.file_uploader("upload csv file")
if uploaded_file:
   df = pd.read("uploaded file")
st.dataframe(df)
st.bar_chart(df["Subject"].value_counts())