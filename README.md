# AI-Resume-Analyzer
A multi-agent AI system that analyzes resumes, scores them, matches them to job descriptions, and generates suggestions. actionable improvement
AI Resume Analyzer + Job Match — Capstone Project
Project Summary

A multi-agent AI system that automates the resume optimization workflow:

Extracts structured information from resumes (skills, experience, education).

Scores resumes against job descriptions and highlights missing skills.

Provides actionable suggestions to improve resumes.

Built with Python backend using Google Gemini (or any LLM) for reasoning.

Outputs are clean JSON, match scores, and improvement suggestions.

Problem Statement

Candidates and recruiters face several challenges in the hiring process:

Unoptimized Resumes: Poorly formatted or incomplete resumes may not pass ATS.

Time-Consuming Manual Review: Manual comparison of resumes and job descriptions is inefficient.

Resume-Job Mismatch: Candidates often don’t know how well their skills match job requirements.

Lack of Actionable Guidance: Candidates rarely receive clear suggestions to improve resumes.

Need for Structured Analysis: Resumes are unstructured, making automated evaluation difficult.

Solution: A multi-agent system to automate resume analysis and improvement, providing actionable insights.

Solution: AI-Powered Resume Analyzer & Job Match
Agents & Roles

Resume Extraction Agent

Extracts key details from resumes: skills, experience, education, achievements.

Works with scanned or poorly formatted resumes.

Resume Parsing Agent

Converts extracted text into structured JSON.

Organizes resume data for easier analysis and matching.

Job Description Agent

Parses job descriptions to extract required skills and role expectations.

Matching Agent

Compares resume JSON with job description JSON.

Generates match scores and highlights missing skills.

Resume Improvement Agent

Provides actionable suggestions to enhance resume content.

Ensures resume is ATS-friendly and recruiter-ready.

Demo Workflow

Paste or upload a resume (PDF support optional).

Agents process the resume step-by-step: extraction → parsing → job matching → improvement.

Outputs displayed in clean JSON format:

Extracted resume

Parsed resume JSON

Parsed job description JSON

Match results (score + missing skills)

Improvement suggestions

Candidates can use insights to optimize resumes and apply more effectively.

Tech Stack

Backend: Python (Flask)

AI Engine: Google Gemini (or any LLM)

Frontend: Minimal/CLI for demo (JSON outputs)

Outputs: JSON, optional PDF/DOCX export

How to Run
# 1. Clone the repository
git clone https://github.com/yourusername/ai-resume-analyzer.git
cd ai-resume-analyzer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set Google Gemini API key
export GOOGLE_API_KEY="your_api_key_here"

# 4. Run demo
python demo_pipeline.py


Sample Output:

{
  "parsed_resume": {...},
  "parsed_jd": {...},
  "match_score": 95,
  "missing_skills": ["AWS", "Docker"],
  "improvements": ["Add summary", "Detail responsibilities"]
}

Benefits

Saves hours of manual resume review.

Provides clear, actionable feedback to candidates.

Improves resume alignment with job requirements.

Modular agent-based design allows scalability and easy maintenance.
