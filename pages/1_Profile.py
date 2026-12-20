
import streamlit as st

from utils.database import create_table, save_profile
from utils.sidebar import render_sidebar


# Page Configuration
st.set_page_config(
    page_title="User Profile | NextSkill AI",
    page_icon="👤",
    layout="wide"
)


# Initialize Database and Sidebar
create_table()
render_sidebar()


# Page Header
st.title("👤 Candidate Profile")
st.write("Let's get to know you better!")
st.divider()


# Candidate Details
st.subheader("Personal Information")

name = st.text_input(
    "Full Name",
    placeholder="Enter your full name"
)

email = st.text_input(
    "Email Address",
    placeholder="Enter your email address"
)


# Education Details
st.subheader("Education & Career Preferences")

education = st.selectbox(
    "Highest Education",
    ["B.Tech", "B.Sc", "BCA", "M.Tech", "MCA", "Other"]
)

interest = st.selectbox(
    "Choose Your Career Interest",
    [
        "Software Development",
        "AI & Machine Learning",
        "Data Science",
        "Cybersecurity",
        "Cloud Computing"
    ]
)

experience = st.selectbox(
    "Experience Level",
    ["Fresher", "Beginner", "Intermediate", "Experienced"]
)


# Save Profile
st.divider()

if st.button("💾 Save Profile", use_container_width=True):

    if name.strip() and email.strip():

        save_profile(
            name.strip(),
            email.strip(),
            education,
            interest,
            experience
        )

        st.success("Your profile has been saved successfully! 🎉")

    else:
        st.warning("Please enter your name and email address.")
