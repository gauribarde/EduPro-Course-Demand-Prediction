import streamlit as st
import pandas as pd

st.set_page_config(page_title="EduPro Predictor", page_icon="🎓")
st.title("🎓 EduPro Course Demand Predictor")
st.write("Fill in course details to predict enrollment!")

st.sidebar.header("Enter Course Details")
price = st.sidebar.slider("Course Price (₹)", 0, 5000, 500)
duration = st.sidebar.slider("Duration (hours)", 1, 100, 20)
rating = st.sidebar.slider("Course Rating", 1.0, 5.0, 4.0)
teacher_rating = st.sidebar.slider("Teacher Rating", 1.0, 5.0, 4.0)
experience = st.sidebar.slider("Teacher Experience (years)", 1, 30, 5)

st.subheader("📊 Course Summary")
col1, col2, col3 = st.columns(3)
col1.metric("Price", f"₹{price}")
col2.metric("Duration", f"{duration} hrs")
col3.metric("Rating", f"{rating} ⭐")

if st.button("🔮 Predict Enrollment!"):
    prediction = int(150 + (rating * 15) + (teacher_rating * 10) - (price * 0.02) + (experience * 2))
    st.success(f"✅ Predicted Enrollments: {prediction} students")
    if prediction > 180:
        st.balloons()
        st.write("🔥 This course will be very popular!")
    else:
        st.write("📈 Moderate demand expected")