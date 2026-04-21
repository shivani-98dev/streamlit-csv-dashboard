import streamlit as st
import pandas as pd

st.title("CSV Viewer")

file = st.file_uploader("Upload CSV", key="main_file")

if file is not None:
    df = pd.read_csv(file, encoding='latin1')
    st.write(df)





data = {
    "Name": ["A", "B", "C"],
    "Marks": [80, 90, 70]
}

df = pd.DataFrame(data)

st.write(df)
st.bar_chart(df["Marks"])
st.line_chart(df["Marks"])
st.area_chart(df["Marks"])

name=st.text_input("Enter your name:")
if name:\

    st.write(f"Hello, {name}!")
options = ["Option 1", "Option 2", "Option 3"]
options=st.selectbox("Select an option:", options)
st.write(f"You selected:{options}")

filtered_data = df[df["Marks"] > 75]
st.write("Filtered Data:")
st.write(filtered_data)

file = st.file_uploader("Upload CSV")

if file:
    df = pd.read_csv(file)
    st.write(df)

