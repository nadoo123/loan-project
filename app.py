import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from database import create_table
from auth import signup, login

st.set_page_config(page_title="Loan Approval Prediction", page_icon="🏦")

create_table()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""


def show_signup_page():
    st.subheader("Create a New Account")
    username = st.text_input("Username", key="su_username")
    email = st.text_input("Email", key="su_email")
    password = st.text_input("Password", type="password", key="su_password")
    confirm = st.text_input("Confirm Password", type="password", key="su_confirm")

    if st.button("Sign Up"):
        ok, message = signup(username, email, password, confirm)
        if ok:
            st.success(message)
        else:
            st.error(message)


def show_login_page():
    st.subheader("Login to Your Account")
    username = st.text_input("Username", key="li_username")
    password = st.text_input("Password", type="password", key="li_password")

    if st.button("Login"):
        ok, message = login(username, password)
        if ok:
            st.session_state.logged_in = True
            st.session_state.username = username.strip()
            st.rerun()
        else:
            st.error(message)


def show_home_page():
    st.header("Loan Approval Prediction System")
    st.write(
        "This project predicts whether a loan application will be "
        "approved or rejected based on the applicant's details."
    )
    st.info("Note: Dashboard uses dummy data at this stage.")


def show_data_page():
    st.header("Data Overview (Dummy Data)")
    data = pd.DataFrame(
        {
            "Applicant Income": [4500, 6000, 3200, 8000, 5200, 2800, 7500, 3900],
            "Loan Amount": [120, 200, 90, 250, 150, 80, 220, 110],
            "Credit History": [1, 1, 0, 1, 1, 0, 1, 0],
            "Loan Status": ["Approved", "Approved", "Rejected", "Approved",
                            "Approved", "Rejected", "Approved", "Rejected"],
        }
    )
    st.dataframe(data)

    st.subheader("Loan Status Count")
    counts = data["Loan Status"].value_counts()
    fig, ax = plt.subplots()
    ax.bar(counts.index, counts.values, color=["green", "red"])
    ax.set_xlabel("Loan Status")
    ax.set_ylabel("Number of Applicants")
    st.pyplot(fig)


def show_prediction_page():
    st.header("Predict Loan Approval")
    income = st.number_input("Applicant Income", min_value=0, value=5000)
    loan_amount = st.number_input("Loan Amount (in thousands)", min_value=0, value=100)
    credit = st.selectbox("Credit History", ["Good (1)", "Bad (0)"])
    married = st.selectbox("Married", ["Yes", "No"])
    education = st.selectbox("Education", ["Graduate", "Not Graduate"])

    if st.button("Predict"):
        # Simulated prediction (no real model yet)
        if credit == "Good (1)" and income >= 3000:
            st.success("Prediction: Loan Approved (simulated)")
        else:
            st.error("Prediction: Loan Rejected (simulated)")


def show_dashboard():
    st.sidebar.title("Menu")
    st.sidebar.write(f"Welcome, {st.session_state.username}")
    page = st.sidebar.radio("Go to", ["Home", "Data Overview", "Prediction"])

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    if page == "Home":
        show_home_page()
    elif page == "Data Overview":
        show_data_page()
    else:
        show_prediction_page()


st.title("Loan Approval Prediction")

if st.session_state.logged_in:
    show_dashboard()
else:
    choice = st.radio("Choose an option", ["Login", "Sign Up"], horizontal=True)
    if choice == "Login":
        show_login_page()
    else:
        show_signup_page()