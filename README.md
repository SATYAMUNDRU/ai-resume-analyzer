# AI Resume Analyzer

AI-powered resume analysis tool built with FastAPI and Python.

## Features

- Upload PDF resumes
- Extract resume text automatically
- Generate resume summary
- Detect technical skills
- Identify missing keywords
- Calculate ATS compatibility score

## Tech Stack

- Python
- FastAPI
- PyPDF2
- Uvicorn

## Installation

```bash
pip install -r requirements.txt
```

Run:

```bash
uvicorn app:app --reload
```

Open:

```bash
http://127.0.0.1:8000/docs
```

## Example Output

- Resume Summary
- Found Skills
- Missing Keywords
- ATS Score

## Future Improvements

- Job Description Matching
- Skill Gap Analysis
- Resume Recommendations
- LLM-powered Resume Review
