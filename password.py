import streamlit as st
import re
import math

st.set_page_config(page_title="Password Strength Analyzer", page_icon="🔐")

st.title("🔐 Real-Time Password Strength Analyzer")
st.write("Type your password below to check its strength instantly.")

password = st.text_input("Enter Password", type="password")

def check_strength(password):
    score = 0
    remarks = []

    if len(password) >= 8:
        score += 1
    else:
        remarks.append("Minimum 8 characters required.")

    if re.search("[A-Z]", password):
        score += 1
    else:
        remarks.append("Add at least one uppercase letter.")

    if re.search("[a-z]", password):
        score += 1
    else:
        remarks.append("Add at least one lowercase letter.")

    if re.search("[0-9]", password):
        score += 1
    else:
        remarks.append("Add at least one number.")

    if re.search("[@#$%^&*!]", password):
        score += 1
    else:
        remarks.append("Add at least one special character.")

    return score, remarks


def entropy(password):
    charset = 0
    if re.search("[a-z]", password):
        charset += 26
    if re.search("[A-Z]", password):
        charset += 26
    if re.search("[0-9]", password):
        charset += 10
    if re.search("[@#$%^&*!]", password):
        charset += 32

    if charset == 0:
        return 0

    return round(len(password) * math.log2(charset), 2)


# -------- OUTPUT -------- #
if password:
    score, remarks = check_strength(password)
    ent = entropy(password)

    percentage = (score / 5) * 100
    st.progress(int(percentage))

    if score <= 2:
        st.error("❌ Weak Password")
    elif score == 3:
        st.warning("⚠️ Medium Password")
    else:
        st.success("✅ Strong Password")

    st.info(f"🔐 Entropy: {ent} bits")

    if remarks:
        st.subheader("Suggestions:")
        for r in remarks:
            st.write("•", r)