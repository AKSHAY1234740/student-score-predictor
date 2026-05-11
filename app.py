import streamlit as st
import joblib
import pandas as pd

# =========================
# SIMPLE LOGIN SYSTEM
# =========================

# Dummy user database
users = {
    "admin": "1234",
    "student": "pass"
}

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

# =========================
# SIGN UP FUNCTION
# =========================
def signup():
    st.subheader("📝 Sign Up")

    new_user = st.text_input("Create Username")
    new_pass = st.text_input("Create Password", type="password")

    if st.button("Sign Up"):
        if new_user in users:
            st.error("⚠ Username already exists")
        else:
            users[new_user] = new_pass
            st.success("✅ Account created successfully")

# =========================
# LOGIN FUNCTION
# =========================
def login():
    st.subheader("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in users and users[username] == password:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success(f"✅ Welcome {username}")
            st.rerun()
        else:
            st.error("❌ Invalid Username or Password")

# =========================
# MAIN APP
# =========================
def main_app():

    # LOAD MODEL
    model = joblib.load("student_model.pkl")
    columns = joblib.load("model_columns.pkl")

    # TITLE
    st.title("🎓 Student Score Predictor")

    st.write(f"👋 Welcome, {st.session_state.username}")

    # Logout button
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    # =========================
    # INPUT FIELDS
    # =========================
    hours = st.number_input("Hours Studied", 0.0, 24.0)
    attendance = st.number_input("Attendance", 0.0, 100.0)
    previous = st.number_input("Previous Score", 0.0, 100.0)
    sleep = st.number_input("Sleep Hours", 0.0, 12.0)

    motivation = st.selectbox("Motivation Level", ["Low", "Medium", "High"])
    teacher = st.selectbox("Teacher Quality", ["Poor", "Average", "Good"])
    school = st.selectbox("School Type", ["Public", "Private"])
    internet = st.selectbox("Internet Access", ["Yes", "No"])
    income = st.selectbox("Family Income", ["Low", "Medium", "High"])
    parent = st.selectbox("Parental Involvement", ["Low", "Medium", "High"])
    education = st.selectbox("Parent Education", ["School", "College"])
    peer = st.selectbox("Peer Influence", ["Negative", "Neutral", "Positive"])
    resources = st.selectbox("Learning Resources", ["Low", "Medium", "High"])
    activities = st.selectbox("Extracurricular Activities", ["Yes", "No"])

    # =========================
    # PREDICTION BUTTON
    # =========================
    if st.button("Predict Score"):

        # Create input dictionary
        data = {
            "Hours_Studied": hours,
            "Attendance": attendance,
            "Previous_Scores": previous,
            "Sleep_Hours": sleep,

            "Motivation_Level": motivation,
            "Teacher_Quality": teacher,
            "School_Type": school,
            "Internet_Access": internet,
            "Family_Income": income,
            "Parental_Involvement": parent,
            "Parental_Education_Level": education,
            "Peer_Influence": peer,
            "Learning_Resources": resources,
            "Extracurricular_Activities": activities
        }

        # Convert to DataFrame
        input_df = pd.DataFrame([data])

        # Apply encoding
        input_df = pd.get_dummies(input_df)

        # Match training columns
        input_df = input_df.reindex(columns=columns, fill_value=0)

        # Predict
        prediction = model.predict(input_df)

        # Fix unrealistic values
        final_score = max(40, min(100, prediction[0]))

        # Convert to integer
        final_score = int(round(final_score))

        # Output
        st.success(f"🎯 Predicted Exam Score: {final_score}")

# =========================
# APP NAVIGATION
# =========================
if not st.session_state.logged_in:

    st.title("🔑 Student Predictor Login System")

    menu = st.sidebar.selectbox(
        "Menu",
        ["Login", "Sign Up"]
    )

    if menu == "Login":
        login()
    else:
        signup()

else:
    main_app()
