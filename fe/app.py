import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Doctor Patient App")

tab1, tab2, tab3 = st.tabs(
    ["Register", "Login", "Logout"]
)

with tab1:

    st.header("Register")

    name = st.text_input("Name", key="reg_name")
    email = st.text_input("Email", key="reg_email")
    password = st.text_input(
        "Password",
        type="password",
        key="reg_password"
    )

    role = st.selectbox(
        "Role",
        ["Doctor", "Patient"],
        key="reg_role"
    )

    if st.button("Register"):

        data = {
            "name": name,
            "email": email,
            "password": password,
            "role": role
        }

        result = requests.post(
            f"{BASE_URL}/register",
            json=data
        )

        st.write(result.text)

with tab2:

    st.header("Login")

    email = st.text_input(
        "Email",
        key="login_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button("Login"):

        data = {
            "email": email,
            "password": password
        }

        result = requests.post(
            f"{BASE_URL}/login",
            json=data
        )

        st.write(result.text)

with tab3:

    st.header("Logout")

    if st.button("Logout"):

        result = requests.post(
            f"{BASE_URL}/logout"
        )

        st.write(result.text)