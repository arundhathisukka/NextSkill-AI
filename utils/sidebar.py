
import streamlit as st


def render_sidebar():

    # Hide Streamlit's default navigation
    st.markdown("""
        <style>
        [data-testid="stSidebarNav"] {
            display: none;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #17112B, #0E1117);
            border-right: 1px solid #392B5C;
        }

        [data-testid="stSidebar"] > div:first-child {
            padding: 1.5rem 1rem;
        }

        .brand {
            text-align: center;
            padding: 10px 0 20px;
        }

        .brand-icon {
            font-size: 42px;
        }

        .brand h2 {
            color: #C4B5FD;
            font-size: 25px;
            margin: 5px 0;
        }

        .brand p {
            color: #A1A1AA;
            font-size: 11px;
        }

        .menu-heading {
            color: #A78BFA;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1.5px;
            margin: 22px 0 10px;
        }

        .tip-card {
            background: #241C3D;
            border: 1px solid #44336D;
            border-radius: 12px;
            padding: 14px;
            color: #DDD6FE;
            font-size: 13px;
            line-height: 1.6;
        }

        [data-testid="stSidebar"] [data-testid="stMetric"] {
            background: #211A35;
            padding: 10px;
            border-radius: 10px;
        }
        </style>
    """, unsafe_allow_html=True)

    with st.sidebar:

        # Brand
        st.markdown("""
            <div class="brand">
                <div class="brand-icon">🎯</div>
                <h2>NextSkill AI</h2>
                <p>Your Personal Career Discovery Platform</p>
            </div>
        """, unsafe_allow_html=True)

        st.divider()

        # Main Menu
        st.markdown(
            '<div class="menu-heading">WORKSPACE</div>',
            unsafe_allow_html=True
        )

        st.page_link("app.py", label="Dashboard", icon="🏠")
        st.page_link("pages/1_Profile.py", label="My Profile", icon="👤")
        st.page_link("pages/2_My_Profile.py", label="Saved Profiles", icon="📁")

        # Career Tools
        st.markdown(
            '<div class="menu-heading">CAREER TOOLS</div>',
            unsafe_allow_html=True
        )

        st.page_link(
            "pages/3_Resume_Analysis.py",
            label="Resume Analyzer",
            icon="📄"
        )

        st.page_link(
            "pages/4_Skill_Gap_Analysis.py",
            label="Skill Insights",
            icon="🧠"
        )

        st.page_link(
            "pages/5_Learning_Roadmap.py",
            label="Learning Journey",
            icon="🚀"
        )

        st.page_link(
            "pages/6_Job_Search.py",
            label="Find Jobs",
            icon="💼"
        )

        st.divider()

        # Overview
        st.markdown("### 📊 Quick Overview")

        skills = st.session_state.get("resume_skills", [])

        st.metric("Skills Identified", len(skills))

        gap = st.session_state.get("skill_gap")

        if gap:
            st.metric("Career Match", f"{gap['score']}%")
        else:
            st.caption("Analyze your skills to view your career match.")

        st.divider()

        # Tip
        st.markdown("""
            <div class="tip-card">
                💡 <b>Your Daily Career Tip</b><br><br>
                Consistency is the key to success.
                Improve one skill every day!
            </div>
        """, unsafe_allow_html=True)

        st.write("")
        st.caption("✨ Powered by NextSkill AI")
