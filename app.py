
import streamlit as st

from resume_parser import extract_resume_text
from matcher import match_resume
from recommendations import generate_recommendations

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide"
)

# CUSTOM CSS

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

h1 {
    color: #2563eb;
    font-weight: 800;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# HEADER

st.title("🤖 AI Resume Analyzer")

st.write(
    "Smart Resume Screening & Job Matching Platform"
)

st.divider()

# SIDEBAR

with st.sidebar:
    st.title("⚙️ Dashboard")
    st.write("AI Resume Analyzer")
    st.info("Upload → Analyze → Improve")
    st.write("Version 1.0")

# INPUT SECTION

st.subheader("📄 Upload Resume")

resume = st.file_uploader(
    "Choose PDF Resume",
    type=["pdf"]
)

st.subheader("💼 Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=180
)

# ANALYSIS

if st.button("🚀 Analyze Resume"):

    if resume and job_description.strip():

        try:
            resume_text = extract_resume_text(resume)

            if not resume_text.strip():
                st.warning("No readable text found in PDF.")

            else:
                result = match_resume(
                    resume_text,
                    job_description
                )

                st.success("Analysis completed!")

                st.divider()

                # SCORE

                st.subheader("📊 Resume Match Score")

                st.metric(
                    "Matching Percentage",
                    f"{result['score']}%"
                )

                st.progress(
                    int(result["score"])
                )

                # SKILLS

                col1, col2 = st.columns(2)

                with col1:

                    st.subheader("✅ Matched Skills")

                    for skill in result["matched_skills"]:
                        st.write(f"✓ {skill}")

                with col2:

                    st.subheader("❌ Missing Skills")

                    for skill in result["missing_skills"]:
                        st.write(f"• {skill}")

                st.divider()

                # RECOMMENDATIONS

                st.subheader("🎯 Learning Recommendations")

                recommendations = generate_recommendations(
                    result["missing_skills"]
                )

                if recommendations:

                    for item in recommendations:

                        with st.expander(
                            f"📚 Learn {item['skill']}"
                        ):

                            st.write(
                                item["recommendation"]
                            )

                else:

                    st.success("No missing skills detected!")

                # ALL SKILLS

                st.divider()

                st.subheader("🧠 Extracted Resume Skills")

                st.write(
                    ", ".join(result["resume_skills"])
                )

                st.caption(
                    "The match score measures skill overlap "
                    "and does not determine hiring suitability."
                )

        except Exception as e:

            st.error(f"Error: {e}")

    else:

        st.warning(
            "Please upload a resume and enter a job description."
        )

st.divider()

st.caption(
    "AI Resume Analyzer | Built with Python and Streamlit"
)

st.info(
    "Fairness notice: This tool evaluates recognized "
    "job-related skills only. It does not assess personal "
    "identity or make hiring decisions. Human review is required."
)