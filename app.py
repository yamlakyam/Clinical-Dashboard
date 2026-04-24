import streamlit as st

st.set_page_config(page_title="IVF Dashboard", layout="wide")

st.title("IVF Clinic Intelligence Dashboard")

st.write("Welcome to the Clinical Decision System 🚀")

st.sidebar.title("Global Filters")
zip_code = st.sidebar.text_input("ZIP Code")
age = st.sidebar.selectbox("Age Group", ["<35", "35-37", "38-40", ">40"])
diagnosis = st.sidebar.selectbox("Diagnosis", ["Tubal", "Male Factor", "Unexplained"])
egg_type = st.sidebar.radio("Egg Type", ["Own Eggs", "Donor Eggs"])

st.success(f"Selected ZIP: {zip_code}")