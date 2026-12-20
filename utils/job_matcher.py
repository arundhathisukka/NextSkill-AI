
from utils.resume_parser import extract_skills
from utils.skill_matcher import compare_skills


def match_job_with_resume(job, candidate_skills):

    title = job.get("title", "") or ""
    description = job.get("description", "") or ""

    job_text = title + " " + description

    required_skills = extract_skills(job_text)

    if not required_skills:
        return {
            "score": None,
            "matched": [],
            "missing": []
        }

    result = compare_skills(
        candidate_skills,
        required_skills
    )

    return result
