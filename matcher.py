
from skill_extractor import extract_skills

def match_resume(resume_text, job_description):

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    if not job_skills:
        return {
            "score": 0,
            "matched_skills": [],
            "missing_skills": [],
            "resume_skills": resume_skills,
            "warning": "No recognized skills found in job description."
        }

    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    score = (
        len(matched_skills) / len(job_skills)
    ) * 100

    return {
        "score": round(score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "resume_skills": resume_skills,
        "warning": None
    }
