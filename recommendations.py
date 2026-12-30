
def generate_recommendations(missing_skills):

    recommendations = {
        "Python": "Learn Python fundamentals and advanced programming.",
        "Java": "Practice Java programming and OOP concepts.",
        "SQL": "Learn database queries and SQL joins.",
        "Machine Learning": "Study supervised and unsupervised learning.",
        "Deep Learning": "Learn neural networks and backpropagation.",
        "TensorFlow": "Practice building neural networks using TensorFlow.",
        "PyTorch": "Learn deep learning with PyTorch.",
        "NLP": "Study Natural Language Processing techniques.",
        "Natural Language Processing": "Practice text processing and NLP models.",
        "Pandas": "Learn data manipulation using Pandas.",
        "NumPy": "Practice numerical computing with NumPy.",
        "Scikit-learn": "Build ML models using Scikit-learn.",
        "Computer Vision": "Study image processing and object detection.",
        "Django": "Build web applications using Django.",
        "Streamlit": "Create interactive Python applications.",
        "Git": "Learn version control using Git.",
        "GitHub": "Practice managing projects on GitHub."
    }

    results = []

    for skill in missing_skills:

        suggestion = recommendations.get(
            skill,
            f"Study and practice {skill}."
        )

        results.append({
            "skill": skill,
            "recommendation": suggestion
        })

    return results
