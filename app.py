
import streamlit as st

st.set_page_config(
    page_title="NextSkill AI",
    page_icon="🎯",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0b1020, #15132b);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

#MainMenu, footer {
    visibility: hidden;
}

.hero {
    background: linear-gradient(120deg, #5125a8, #312e81, #171c42);
    padding: 42px 38px;
    border-radius: 22px;
    border: 1px solid #6551ad;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 12px;
}

.hero p {
    color: #e0ddff;
    font-size: 17px;
}

.brand {
    color: #c4b5fd;
    font-size: 14px;
    font-weight: bold;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.section-title {
    color: #f8fafc;
    font-size: 24px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

div[data-testid="stMetric"] {
    background: #191d35;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #34365b;
}

div[data-testid="stMetricLabel"] {
    color: #c4b5fd;
}

div[data-testid="stMetricValue"] {
    color: white;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #171b30;
    border: 1px solid #34365b;
    border-radius: 16px;
    padding: 10px;
}

.stButton button {
    background: linear-gradient(90deg, #7c3aed, #6366f1);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

.stButton button:hover {
    border: 1px solid #c4b5fd;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# BRAND HEADER
st.markdown("""
<div class="brand">
    ✦ NEXTSKILL AI
</div>
""", unsafe_allow_html=True)


# HERO SECTION
st.markdown("""
<div class="hero">
    <h1>Build Your Future With AI ✨</h1>
    <p>
        Discover your strengths, identify skill gaps,
        explore opportunities and prepare for your dream career.
    </p>
    <p><b>Discover Skills. Explore Opportunities. Shape Your Future.</b></p>
</div>
""", unsafe_allow_html=True)


# STUDENT DATA
skills = st.session_state.get("resume_skills", [])

job_title = st.session_state.get(
    "job_roadmap_title", "Not selected"
)

result = st.session_state.get("skill_gap")

matched_count = len(result["matched"]) if result else 0
missing_count = len(result["missing"]) if result else 0


# OVERVIEW
st.markdown(
    '<div class="section-title">📊 Your Career Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🧠 Skills Detected", len(skills))

with col2:
    st.metric("🎯 Matched Skills", matched_count)

with col3:
    st.metric("📚 Skills to Learn", missing_count)


# RESUME SECTION
st.markdown(
    '<div class="section-title">📄 Resume Overview</div>',
    unsafe_allow_html=True
)

with st.container(border=True):
    if skills:
        st.success(f"Your resume contains {len(skills)} detected skills.")
        st.write(", ".join(skills))
    else:
        st.info("Upload your resume to discover your technical skills.")

    st.write("**Selected Career:**", job_title)


# FEATURES
st.markdown(
    '<div class="section-title">🚀 Explore Your Career Tools</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("### 👤 Student Profile")
        st.write("Manage your personal and educational information.")
        st.page_link(
            "pages/1_Profile.py",
            label="Explore Profile",
            icon=":material/person:"
        )

    with st.container(border=True):
        st.markdown("### 📄 Resume Intelligence")
        st.write("Upload your resume and discover your technical skills.")
        st.page_link(
            "pages/3_Resume_Analysis.py",
            label="Analyze Resume",
            icon=":material/description:"
        )

    with st.container(border=True):
        st.markdown("### 🎯 Learning Roadmap")
        st.write("Follow a personalized learning journey.")
        st.page_link(
            "pages/5_Learning_Roadmap.py",
            label="View Roadmap",
            icon=":material/school:"
        )

with col2:
    with st.container(border=True):
        st.markdown("### 📊 Skill Gap Analysis")
        st.write("Compare your skills with your target career.")
        st.page_link(
            "pages/4_Skill_Gap_Analysis.py",
            label="Analyze Skills",
            icon=":material/analytics:"
        )

    with st.container(border=True):
        st.markdown("### 💼 Job Opportunities")
        st.write("Explore job opportunities matching your profile.")
        st.page_link(
            "pages/6_Job_Search.py",
            label="Explore Jobs",
            icon=":material/work:"
        )

    with st.container(border=True):
        st.markdown("### 📋 Saved Profiles")
        st.write("View your saved student profiles.")
        st.page_link(
            "pages/2_My_Profile.py",
            label="View Profiles",
            icon=":material/folder:"
        )


# FOOTER
st.divider()

st.markdown("""
<div style="text-align:center; color:#9ca3af; padding:15px;">
    ✦ NextSkill AI | Empowering Students Through Intelligent Career Guidance
    <br><br>
    Discover • Learn • Grow
</div>
""", unsafe_allow_html=True)
