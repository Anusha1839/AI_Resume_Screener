import streamlit as st
from utils import extract_resume_text, clean_text, extract_skills, semantic_match

st.set_page_config(page_title="Smart ATS", layout="wide")

# -----------------------------
# GLOBAL CSS (COMMON FOR ALL)
# -----------------------------
st.markdown("""
<style>
.card {
    padding: 25px;
    border-radius: 18px;
    margin-bottom: 20px;
    background: linear-gradient(135deg, #c9d6ff, #e2b0ff);
    color: #1f2937;
    box-shadow: 0 6px 20px rgba(0,0,0,0.1);
    animation: fadeIn 0.6s ease-in-out;
}

.title {
    text-align:center;
    font-size:40px;
    font-weight:bold;
    color:#00FFD1;
}

.subtitle {
    text-align:center;
    color:white;
    margin-bottom:20px;
}

@keyframes fadeIn {
    from {opacity:0; transform:translateY(20px);}
    to {opacity:1; transform:translateY(0);}
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# NAVIGATION
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

if "page" not in st.session_state:
    st.session_state.page = "home"

if col1.button("🏠 Home"):
    st.session_state.page = "home"

if col2.button("📄 Resume Screener"):
    st.session_state.page = "single"

if col3.button("🏆 Ranking"):
    st.session_state.page = "multi"

if col4.button("ℹ️ About"):
    st.session_state.page = "about"

# =====================================================
# 🏠 HOME
# =====================================================
if st.session_state.page == "home":

    st.markdown('<div class="title">🎯 Smart Resume Analyzer</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">AI-Powered Resume Screening & Candidate Ranking System</div>', unsafe_allow_html=True)

    # Stats
    #col2, col3, col4 = st.columns(3)
    #col1.metric("Accuracy Rate", "95%")
   # col2.metric("Analysis Time", "2s")
   # col3.metric("Skills Tracked", "25+")
  #  col4.metric("Powered", "AI")

    # Welcome
    st.markdown("""
    <div class="card">
    <h3> Welcome to Smart Resume Analyzer☺️</h3>
    <p>
    The Smart Resume Analyzer is designed to simplify the process of evaluating resumes for both job seekers and recruiters.
    Many candidates are unsure whether their resumes meet job requirements, while recruiters often spend significant time reviewing applications manually.
    This system bridges that gap by providing an intelligent and automated solution.
    </p>
    <p>
    Using advanced Natural Language Processing (NLP) and semantic analysis, the tool evaluates resumes not just based on keywords,
    but by understanding the context and meaning of the content. This results in more accurate and reliable insights.
    </p>
    </div>
    """, unsafe_allow_html=True)

    # How it works
    st.markdown("""
    <div class="card">
    <h3>⚙️ How It Works</h3>
    <p>
    The process begins by uploading a resume and entering a job description. The system extracts and cleans the text,
    identifies relevant skills, and compares both documents using AI-based semantic matching.
    It then generates a skill score and an AI score, helping users clearly understand how well their resume aligns with the job role.
    </p>
    </div>
    """, unsafe_allow_html=True)

    # Features
    st.markdown("""
    <div class="card">
    <h3>🚀 Key Features</h3>
    <p>
    The application supports both single resume analysis and batch processing for comparing multiple candidates.
    It uses semantic AI matching to evaluate resumes beyond keywords and provides detailed skill gap analysis,
    enabling users to improve their profiles effectively.
    </p>
    </div>
    """, unsafe_allow_html=True)

    # Why use
    st.markdown("""
    <div class="card">
    <h3>💡 Why Use This Tool?</h3>
    <p>
    This tool helps users understand how modern ATS systems evaluate resumes and provides instant, data-driven feedback.
    It saves time, improves accuracy, and ensures privacy since all processing is performed locally without sharing data externally.
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.success("Start now: Use Resume Screener or Ranking above🔼")

# =====================================================
# 📄 SINGLE
# =====================================================
elif st.session_state.page == "single":

    st.header("📄 Resume Screener")

    file = st.file_uploader("Upload Resume", type=["pdf", "docx"])
    jd = st.text_area("Enter Job Description")

    if st.button("Analyze"):
        if file and jd.strip():

            with open(file.name, "wb") as f:
                f.write(file.getbuffer())

            r = extract_resume_text(file.name)
            r_clean = clean_text(r)
            r_skills = extract_skills(r_clean)

            jd_clean = clean_text(jd)
            jd_skills = extract_skills(jd_clean)

            matched = list(set(r_skills) & set(jd_skills))
            missing = list(set(jd_skills) - set(r_skills))

            skill_score = (len(matched)/len(jd_skills))*100 if jd_skills else 0
            ai_score = semantic_match(r_clean, jd_clean)

            st.success(f"Skill Score: {skill_score:.2f}%")
            st.info(f"AI Score: {ai_score:.2f}%")

            st.write("Matched Skills:")
            for s in matched:
                st.write("-", s)

            st.write("Missing Skills:")
            for s in missing:
                st.write("-", s)

# =====================================================
# 🏆 MULTI
# =====================================================
elif st.session_state.page == "multi":

    st.header("🏆 Ranking")

    files = st.file_uploader("Upload Resumes", accept_multiple_files=True)
    jd = st.text_area("Enter Job Description")

    if st.button("Analyze Candidates"):
        if files and jd.strip():

            jd_clean = clean_text(jd)

            results = []

            for f in files[:10]:
                with open(f.name, "wb") as file:
                    file.write(f.getbuffer())

                text = extract_resume_text(f.name)
                clean_r = clean_text(text)

                score = semantic_match(clean_r, jd_clean)

                results.append({"name": f.name, "score": score})

            results = sorted(results, key=lambda x: x["score"], reverse=True)

            st.success(f"Total Candidates: {len(results)}")

            for i, r in enumerate(results):
                st.write(f"{i+1}. {r['name']} - {r['score']:.2f}%")

# =====================================================
# ℹ️ ABOUT
# =====================================================
elif st.session_state.page == "about":

    st.markdown('<div class="title">ℹ️ About This Project</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Learn more about the technology and methodology behind this tool</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>📘 Project Overview</h3>
    <p>
    The Smart Resume Analyzer is an AI-powered system designed to bridge the gap between job seekers and recruiters.
    Traditional resume screening relies heavily on keyword matching, which can miss qualified candidates.
    This system overcomes that limitation by using semantic similarity to understand the meaning and context of resume content.
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>🛠️ Technology Stack</h3>
    <p>
    The application is built using Streamlit for the user interface and Python for backend processing.
    It uses Sentence Transformers for generating embeddings, scikit-learn for similarity calculations,
    PyPDF and python-docx for document parsing, and NLTK for text preprocessing.
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>📥 Input & 📤 Output</h3>
    <p>
    Input - The system accepts resumes in PDF or DOCX format along with a job description.
    
    Output - It generates outputs as skill match score, AI semantic score, matched skills,
    missing skills, and ranking of candidates when multiple resumes are uploaded.
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>📐 Scoring Methodology</h3>
    <p>
    The evaluation is based on two key metrics: 
                
    - The skill score, which measures keyword matches
                
    - The AI score, which calculates semantic similarity using embeddings and cosine similarity.
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>⚙️ Applications</h3>
    <p>
    This system can be used for resume optimization, recruitment shortlisting,
    career counseling, and placement support in educational institutions.
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>⚠️ Limitations & Future Scope</h3>
    <p>
    The system has a limited predefined skill database and depends on text quality.
    Future enhancements include expanding skills, adding multi-language support,
    integrating with job portals, and providing resume improvement suggestions.
    </p>
    </div>
    """, unsafe_allow_html=True)