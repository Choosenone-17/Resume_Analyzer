import re
import spacy
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')
nlp = spacy.load("en_core_web_sm")

def extract_text(file_path):
    text = ""
    with open(file_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

def clean(text):
    return re.sub(r'[^a-zA-Z ]', ' ', text).lower()

def extract_contact(text):
    email = re.findall(r"\S+@\S+", text)
    phone = re.findall(r"\d{10}", text)
    return email, phone

def extract_skills(text):
    skills_db = [
        "python","machine learning","deep learning","nlp",
        "data analysis","web development","backend","frontend"
    ]

    found = []
    for skill in skills_db:
        if skill in text:
            found.append(skill)

    return found

def match(resume, jd):
    emb1 = model.encode(resume, convert_to_tensor=True)
    emb2 = model.encode(jd, convert_to_tensor=True)

    score = util.cos_sim(emb1, emb2)
    return round(float(score[0][0]) * 100, 2)

def role_prediction(skills):
    roles = {
        "Data Scientist": ["python","machine learning"],
        "Web Developer": ["html","css","javascript"],
        "Backend Dev": ["python","flask","django"]
    }
    scores = {r: len(set(v).intersection(skills)) for r,v in roles.items()}
    return max(scores, key=scores.get)

def skill_gap(skills, jd):
    return list(set(jd.split()) - set(skills))[:10]

def analyze_all(text, jd):
    ctext = clean(text)
    cjd = clean(jd)

    skills = extract_skills(ctext)
    score = match(ctext, cjd)
    role = role_prediction(skills)
    gap = skill_gap(skills, cjd)
    email, phone = extract_contact(text)

    return {
        "skills": skills,
        "score": score,
        "role": role,
        "gap": gap,
        "email": email,
        "phone": phone
    }
def explain_match(resume, jd):
    resume_words = set(resume.split())
    jd_words = set(jd.split())

    matched = resume_words.intersection(jd_words)
    missing = jd_words - resume_words

    return list(matched)[:10], list(missing)[:10]