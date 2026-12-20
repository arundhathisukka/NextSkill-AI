
from utils.sidebar import render_sidebar

render_sidebar()
import streamlit as st
from utils.roadmap_generator import generate_roadmap
from utils.database import create_progress_table, get_learning_progress, set_learning_progress

create_progress_table()

st.title("🎯 Personalized Learning Roadmap")
st.write("Track your learning journey and achieve your career goals!")

job_skills = st.session_state.get("job_roadmap_skills")
job_title = st.session_state.get("job_roadmap_title")

if job_skills is not None:
    missing_skills = job_skills
    current_job = job_title
    st.subheader(f"Roadmap for: {current_job}")
else:
    result = st.session_state.get("skill_gap")

    if result is None:
        st.warning("Please complete Skill Gap Analysis or select a job first.")
        st.stop()

    missing_skills = result["missing"]
    current_job = st.session_state.get("selected_job", "Selected Job")
    st.subheader("Your Learning Goals")

if not missing_skills:
    st.success("Great! No missing skills for this role.")
else:
    roadmap = generate_roadmap(missing_skills)

    progress = get_learning_progress(current_job)

    completed_count = sum(
        1 for item in roadmap
        if progress.get(item["skill"], False)
    )

    total_count = len(roadmap)
    percentage = int((completed_count / total_count) * 100)

    st.metric("Learning Progress", f"{percentage}%")
    st.progress(percentage / 100)

    for index, item in enumerate(roadmap, start=1):

        skill = item["skill"]
        previous_status = progress.get(skill, False)

        with st.expander(f"Step {index}: {skill}", expanded=True):

            st.write(f"**Task:** {item['task']}")
            st.write(f"**Learning Resource:** {item['resource_name']}")

            if item["resource_url"]:
                st.link_button(
                    "Start Learning",
                    item["resource_url"],
                    key=f"resource_{index}_{skill}"
                )

            completed = st.checkbox(
                f"Completed {skill}",
                value=previous_status,
                key=f"completed_{current_job}_{skill}"
            )

            if completed != previous_status:
                set_learning_progress(current_job, skill, completed)
                st.rerun()

    st.success(f"You have completed {completed_count} out of {total_count} learning goals!")
