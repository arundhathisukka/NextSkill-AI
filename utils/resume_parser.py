
from pypdf import PdfReader
from io import BytesIO
import re

def extract_text(pdf_file):
    reader = PdfReader(BytesIO(pdf_file))
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def extract_skills(text):

    skill_list = [
        "Java",
        "Python",
        "C",
        "C++",
        "HTML",
        "CSS",
        "JavaScript",
        "SQL",
        "MySQL",
        "Machine Learning",
        "Deep Learning",
        "Artificial Intelligence",
        "Data Science",
        "React",
        "Node.js",
        "Git",
        "GitHub",
        "Streamlit",
        "Flask",
        "Django"
    ]

    found_skills = []

    for skill in skill_list:
        pattern = r"(?<![A-Za-z0-9])" + re.escape(skill) + r"(?![A-Za-z0-9])"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills
