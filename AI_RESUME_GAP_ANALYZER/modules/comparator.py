from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def analyze_skill_gap(resume_skills, job_skills):

    resume_set = set(resume_skills)
    job_set = set(job_skills)

    matched = list(resume_set & job_set)
    missing = list(job_set - resume_set)

    return matched, missing


def calculate_similarity(resume_text, job_text):
    tfidf = TfidfVectorizer()

    vectors = tfidf.fit_transform([resume_text, job_text])

    score = cosine_similarity(vectors[0:1], vectors[1:2])

    return round(score[0][0] * 100, 2)