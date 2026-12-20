
def compare_skills(candidate_skills, required_skills):

    candidate = {skill.lower() for skill in candidate_skills}
    required = {skill.lower() for skill in required_skills}

    matched = candidate.intersection(required)
    missing = required.difference(candidate)

    if len(required) == 0:
        score = 0
    else:
        score = (len(matched) / len(required)) * 100

    return {
        "matched": sorted(matched),
        "missing": sorted(missing),
        "score": round(score, 2)
    }
