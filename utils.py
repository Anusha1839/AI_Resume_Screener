from pypdf import PdfReader
import docx
import re
import nltk
from nltk.corpus import stopwords
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st

# -----------------------------
# Stopwords
# -----------------------------
try:
    stop_words = set(stopwords.words('english'))
except:
    nltk.download('stopwords')
    stop_words = set(stopwords.words('english'))

# -----------------------------
# Load Model (Cached)
# -----------------------------
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

# -----------------------------
# Extract Resume Text
# -----------------------------
def extract_text_from_pdf(file_path):
    text = ""
    try:
        reader = PdfReader(file_path)
        for page in reader.pages:
            text += page.extract_text() or ""
    except:
        pass
    return text


def extract_text_from_docx(file_path):
    text = ""
    try:
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except:
        pass
    return text


def extract_resume_text(file_path):
    if file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        return extract_text_from_docx(file_path)
    return ""

# -----------------------------
# Clean Text
# -----------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()

    words = text.split()
    words = [w for w in words if w not in stop_words]

    return " ".join(words[:300])  # limit for speed

# -----------------------------
# Skills
# -----------------------------
SKILLS_DB = [
    "python", "java", "c++", "machine learning", "deep learning",
    "nlp", "data analysis", "data science", "tensorflow", "pytorch",
    "sql", "mysql", "mongodb", "excel", "power bi",
    "tableau", "html", "css", "javascript", "react",
    "nodejs", "flask", "django", "git", "github"
]

def extract_skills(text):
    text = text.lower()
    found = set()

    for skill in SKILLS_DB:
        if skill in text:
            found.add(skill)

    return list(found)

# -----------------------------
# AI Matching (Fast)
# -----------------------------
@st.cache_data
def semantic_match(resume_text, jd_text):
    if not resume_text or not jd_text:
        return 0

    resume_text = resume_text[:500]
    jd_text = jd_text[:500]

    emb1 = model.encode(resume_text)
    emb2 = model.encode(jd_text)

    score = cosine_similarity([emb1], [emb2])[0][0]

    return score * 100