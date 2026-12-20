from utils.sidebar import render_sidebar

render_sidebar()
import streamlit as st
from utils.skill_matcher import compare_skills

st.title("📊 Skill Gap Analysis")

st.write("Compare your resume skills with job requirements.")

# Sample job requirements for our first version
job_roles = {
    "Java Developer": [
        "Java",
        "SQL",
        "Spring Boot",
        "Git",
        "REST API"
    ],

    "Python Developer": [
        "Python",
        "SQL",
        "Django",
        "Flask",
        "Git"
    ],

    "Machine Learning Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "SQL",
        "Data Science"
    ]
}

candidate_skills = st.session_state.get("resume_skills", [])

if not candidate_skills:

    st.warning("Please upload and analyze your resume first.")

else:

    st.subheader("Your Extracted Skills")
    st.write(", ".join(candidate_skills))

    selected_job = st.selectbox(
        "Select a Job Role",
        list(job_roles.keys())
    )

    if st.button("Analyze Skill Gap"):

        required_skills = job_roles[selected_job]

        result = compare_skills(
            candidate_skills,
            required_skills
        )
        st.session_state["skill_gap"] = result
        st.session_state["selected_job"] = selected_job

        st.divider()

        st.subheader("Job Compatibility")

        st.metric(
            "Match Percentage",
            f"{result['score']}%"
        )

        st.progress(result["score"] / 100)

        st.subheader("✅ Matched Skills")

        if result["matched"]:
            st.write(", ".join(result["matched"]))
        else:
            st.info("No matching skills found.")

        st.subheader("❌ Missing Skills")

        if result["missing"]:
            st.write(", ".join(result["missing"]))
        else:
            st.success("You have all the required skills!")
