import streamlit as st

st.title(" Student Marks Calculator")

maths = st.number_input("Enter Maths Marks:", min_value=0, max_value=100, step=1)
science = st.number_input("Enter Science Marks:", min_value=0, max_value=100, step=1)
english = st.number_input("Enter English Marks:", min_value=0, max_value=100, step=1)
telugu = st.number_input("Enter Telugu Marks:", min_value=0, max_value=100, step=1)
hindi = st.number_input("Enter Hindi Marks:", min_value=0, max_value=100, step=1)

if st.button("Calculate Result"):
    total = maths + science + english + telugu + hindi
    percentage = total / 5

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "Fail"

    st.success(f"✅ Total Marks: {total}")
    st.success(f"📊 Percentage: {percentage:.2f}%")
    st.success(f"🎓 Grade: {grade}")
