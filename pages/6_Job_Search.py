
from utils.sidebar import render_sidebar

render_sidebar()
import streamlit as st
from utils.adzuna_api import search_jobs
from utils.job_matcher import match_job_with_resume

st.title("💼 Explore Job Opportunities")

st.write("Find job opportunities based on your skills and interests.")

with st.form("job_search_form"):
    keyword = st.text_input(
        "Enter job role",
        placeholder="Example: Java Developer"
    )

    location = st.text_input(
        "Enter location",
        value="Hyderabad"
    )

    submitted = st.form_submit_button("Search Jobs")


if submitted:
    if not keyword.strip():
        st.warning("Please enter a job role.")

    else:
        try:
            with st.spinner("Fetching job listings..."):
                jobs = search_jobs(
                    keyword.strip(),
                    location.strip()
                )

            if jobs:
                candidate_skills = st.session_state.get(
                    "resume_skills", []
                )

                if not candidate_skills:
                    st.warning(
                        "Upload your resume in Resume Analysis "
                        "to get personalized job recommendations."
                    )

                ranked_jobs = []

                for job in jobs:
                    result = match_job_with_resume(
                        job,
                        candidate_skills
                    )

                    ranked_jobs.append({
                        "job": job,
                        "result": result
                    })

                ranked_jobs.sort(
                    key=lambda item: (
                        item["result"]["score"] is not None,
                        item["result"]["score"] or -1
                    ),
                    reverse=True
                )

                st.success(
                    f"Found {len(jobs)} job listings!"
                )

                for item_index, item in enumerate(ranked_jobs):
                    job = item["job"]
                    result = item["result"]

                    with st.container(border=True):

                        st.subheader(
                            job.get("title", "Job Title")
                        )

                        company = job.get("company", {})
                        st.write(
                            f"**Company:** "
                            f"{company.get('display_name', 'Not specified')}"
                        )

                        job_location = job.get("location", {})
                        st.write(
                            f"**Location:** "
                            f"{job_location.get('display_name', 'Not specified')}"
                        )

                        if result["score"] is not None and candidate_skills:

                            st.metric(
                                "Your Skill Match",
                                f"{result['score']}%"
                            )

                            st.write("**Matching Skills:**")
                            st.write(
                                ", ".join(result["matched"])
                                if result["matched"]
                                else "No matching skills found"
                            )

                            st.write("**Skills to Learn:**")
                            st.write(
                                ", ".join(result["missing"])
                                if result["missing"]
                                else "No missing skills detected!"
                            )

                            if result["missing"]:
                                if st.button(
                                    "Create Learning Roadmap",
                                    key=f"roadmap_{item_index}"
                                ):
                                    st.session_state["job_roadmap_skills"] = (
                                        result["missing"]
                                    )

                                    st.session_state["job_roadmap_title"] = (
                                        job.get("title", "Selected Job")
                                    )

                                    st.success(
                                        "Learning roadmap created! "
                                        "Open Learning Roadmap."
                                    )

                        else:
                            st.info(
                                "Skill match is not available for this job."
                            )

                        salary_min = job.get("salary_min")
                        salary_max = job.get("salary_max")

                        if salary_min and salary_max:
                            st.write(
                                f"**Salary:** {salary_min} - {salary_max}"
                            )

                        job_url = job.get("redirect_url")

                        if job_url:
                            st.link_button("View Job", job_url)

            else:
                st.info(
                    "No jobs found. Try another keyword or location."
                )

        except Exception as e:
            st.error(f"Error details: {e}")
