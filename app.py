import streamlit as st
import pandas as pd
import re
import matplotlib.pyplot as plt

st.set_page_config(page_title="Password Strength Analyzer", layout="centered")

st.title("🔐 Password Strength Analyzer")
st.write("Analyze password strength and detect weak patterns.")

# ===============================
# Strength Checking Function
# ===============================
def check_strength(password):
    length = len(password)

    has_lower = re.search("[a-z]", password)
    has_upper = re.search("[A-Z]", password)
    has_digit = re.search("[0-9]", password)
    has_special = re.search("[@#$%^&*!]", password)

    if len(set(password)) == 1:
        return "Very Weak"

    if length < 6:
        return "Very Weak"

    if password.isdigit():
        return "Very Weak"

    if has_lower and has_upper and has_digit and has_special and length >= 8:
        return "Very Strong"

    if has_lower and has_upper and has_digit:
        return "Strong"

    if has_lower and has_digit:
        return "Medium"

    if password.isalpha():
        return "Weak"

    return "Medium"


# ===============================
# File Upload Section
# ===============================
uploaded_file = st.file_uploader("Upload Password Dataset (CSV)", type=["csv"])

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)

    if "password" not in data.columns:
        st.error("CSV must contain a column named 'password'")
    else:
        data["Strength"] = data["password"].apply(check_strength)

        st.subheader("📊 Dataset Preview")
        st.dataframe(data.head())

        strength_count = data["Strength"].value_counts()

        st.subheader("📈 Strength Distribution")

        fig, ax = plt.subplots()
        ax.bar(strength_count.index, strength_count.values)
        ax.set_xlabel("Strength Level")
        ax.set_ylabel("Count")
        ax.set_title("Password Strength Distribution")

        st.pyplot(fig)

        st.subheader("🔎 Weak Pattern Detection")

        for pwd in data["password"]:
            if pwd.isdigit():
                st.write(f"{pwd} -> Only numbers")
            if "123" in pwd:
                st.write(f"{pwd} -> Contains '123'")
            if pwd.lower() in ["password", "admin", "qwerty"]:
                st.write(f"{pwd} -> Common leaked password")

else:
    st.info("Please upload a CSV file to begin.")
