
import re

SKILLS = [
    "Python",
    "Java",
    "C++",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "TensorFlow",
    "PyTorch",
    "NLP",
    "Natural Language Processing",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Django",
    "Flask",
    "Streamlit",
    "HTML",
    "CSS",
    "JavaScript",
    "Git",
    "GitHub",
    "Computer Vision"
]

def extract_skills(resume_text):

    found_skills = []

    text = resume_text.lower()

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills
