
from utils.sidebar import render_sidebar

render_sidebar()
import streamlit as st
from utils.resume_parser import extract_text, extract_skills

st.title("📄 Resume Analysis")

st.write("Upload your resume to discover your technical skills.")

uploaded_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button("Analyze Resume"):

        try:
            pdf_text = extract_text(uploaded_file.getvalue())

            if not pdf_text.strip():
                st.warning("No readable text found in this PDF.")
            else:
                skills = extract_skills(pdf_text)
                st.session_state["resume_skills"] = skills

                st.success("Resume analyzed successfully!")

                st.subheader("Extracted Skills")

                if skills:
                    st.write(", ".join(skills))
                else:
                    st.info("No matching skills found.")

                with st.expander("View Extracted Resume Text"):
                    st.text(pdf_text)

        except Exception as e:
            st.error(f"Unable to analyze resume: {e}")
