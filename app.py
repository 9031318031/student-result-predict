import streamlit as st
import numpy as np

st.set_page_config(page_title="Student Result Prediction", page_icon="🎓")

st.title("🎓 Student Result Prediction App")
st.write("Predict whether a student will Pass or Fail")

study_hours = st.number_input("Study Hours per Day", 0.0, 24.0)
attendance = st.number_input("Attendance (%)", 0.0, 100.0)
previous_marks = st.number_input("Previous Marks", 0.0, 100.0)

if st.button("Predict Result"):
    if study_hours >= 4 and attendance >= 60 and previous_marks >= 50:
        st.success("✅ Student is likely to PASS")
    else:
        st.error("❌ Student is likely to FAIL")
