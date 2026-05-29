from fastapi import FastAPI, UploadFile, File
from dotenv import load_dotenv
import PyPDF2
import requests
import os
import io

load_dotenv()

app = FastAPI(title="AI Resume Analyzer")

HF_API_TOKEN = os.getenv("HF_API_TOKEN")

API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"

headers = {
    "Authorization": f"Bearer {HF_API_TOKEN}"
}


def extract_text_from_pdf(file_bytes):
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
    text = ""

    for page in pdf_reader.pages:
        text += page.extract_text() or ""

    return text


def summarize_resume(text):
    lines = text.split("\n")
    clean_lines = [line.strip() for line in lines if len(line.strip()) > 40]

    summary = " ".join(clean_lines[:5])

    if not summary:
        summary = text[:700]

    return summary


@app.get("/")
def home():
    return {"message": "AI Resume Analyzer using Hugging Face is running!"}


@app.post("/analyze-resume")
async def analyze_resume(file: UploadFile = File(...)):
    file_bytes = await file.read()
    resume_text = extract_text_from_pdf(file_bytes)

    summary = summarize_resume(resume_text)

    skills_keywords = [
        "Python", "FastAPI", "Machine Learning", "Deep Learning",
        "NLP", "LLM", "RAG", "LangChain", "AWS", "Azure",
        "React", "SQL", "Docker", "Kubernetes"
    ]

    found_skills = [
        skill for skill in skills_keywords
        if skill.lower() in resume_text.lower()
    ]

    missing_keywords = [
        skill for skill in skills_keywords
        if skill.lower() not in resume_text.lower()
    ]

    ats_score = min(100, 60 + len(found_skills) * 3)

    return {
        "filename": file.filename,
        "summary": summary,
        "found_skills": found_skills,
        "missing_keywords": missing_keywords,
        "ats_score": ats_score
    }