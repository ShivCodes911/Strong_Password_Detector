import streamlit as st
import re

# Page configuration
st.set_page_config(page_title="Password Strength Checker")

# Function to check password strength
def check_password_strength(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase checking
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase check
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Digit check
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Add at least one digit.")

    # Special character check
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Determine strength
    if score == 5:
        strength = "Very Strong 🔐"
    elif score == 4:
        strength = "Strong 💪"
    elif score == 3:
        strength = "Moderate ⚠"
    else:
        strength = "Weak ❌"

    return strength, feedback, score

# UI
st.title("🔐 Password Strength Checker")

password = st.text_input("Enter your password:", type="password")

if password:
    strength, feedback, score = check_password_strength(password)

    st.subheader(f"Strength: {strength}")
    st.progress(score / 5)

    if feedback:
        st.warning("Suggestions to improve:")
        for f in feedback:
            st.markdown(f"- {f}")