# AI Resume Analyzer

An AI-powered Resume Analyzer built with Python and Streamlit. It extracts skills from PDF resumes, compares them with job descriptions, calculates a skill match score, and recommends skills to improve.

## Features

- Upload PDF resumes.
- Extract resume text automatically.
- Identify technical skills.
- Compare resume skills with job requirements.
- Calculate a skill match percentage.
- Display matched and missing skills.
- Recommend learning resources for missing skills.
- Interactive Streamlit dashboard.

## Technologies Used

- Python
- Streamlit
- PyMuPDF
- Pandas
- Scikit-learn
- Regular Expressions
- Git and GitHub

## Project Structure

```text
AI-Resume-Analyzer/
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── matcher.py
├── recommendations.py
├── requirements.txt
├── .gitignore
└── tests/
    ├── __init__.py
    └── test_matcher.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/selva713/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## How It Works

1. Upload a PDF resume.
2. Enter the target job description.
3. The application extracts text from the resume.
4. It identifies recognized technical skills.
5. It compares resume skills with job requirements.
6. It calculates the percentage of recognized job skills matched.
7. It displays missing skills and learning recommendations.

## Important Note

The matching percentage is a simple comparison of recognized skills. It is not a validated measure of candidate suitability and should not be used to make automatic hiring decisions. Human review is necessary.

## Developer

**Selvam Senthil**

Aspiring AI Engineer

## GitHub Repository

https://github.com/selva713/AI-Resume-Analyzer