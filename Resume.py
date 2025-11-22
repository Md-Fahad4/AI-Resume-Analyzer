import os
from kaggle_secrets import UserSecretsClient
import requests

# 🔑 Setup API key
try:
    GOOGLE_API_KEY = UserSecretsClient().get_secret("GOOGLE_API_KEY")
    os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY
    print("✅ Gemini API key setup complete.")
except Exception as e:
    print("🔑 Authentication Error: Please add 'GOOGLE_API_KEY' to your Kaggle secrets.")
    raise e
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"

def generate_text_rest(model_name: str, prompt: str) -> str:
    # ✅ Correct endpoint: generateContent
    url = f"{BASE_URL}/{model_name}:generateContent?key={GOOGLE_API_KEY}"

    payload = {
        "contents": [
            {"role": "user", "parts": [{"text": prompt}]}
        ],
        "generationConfig": {"temperature": 0.2}
    }

    response = requests.post(url, json=payload, timeout=30)
    response.raise_for_status()
    data = response.json()

    try:
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        return str(data)
class Agent:
    def __init__(self, name: str, model_name: str, instruction: str):
        self.name = name
        self.model_name = model_name
        self.instruction = instruction

    def run(self, user_input: str) -> str:
        prompt = f"{self.instruction}\n\nINPUT:\n{user_input}"
        output = generate_text_rest(self.model_name, prompt)
        print(f"✅ [{self.name}] received input:\n{user_input}\n")
        return output
        
resume_extraction_agent = Agent(
    name="ResumeExtractionAgent",
    model_name="gemini-2.5-flash-lite",   # ✅ valid model
    instruction="Extract the key details from the resume text."
)

resume_parser_agent = Agent(
    name="ResumeParserAgent",
    model_name="gemini-2.5-flash-lite",
    instruction="Parse the extracted resume text into JSON with name, email, skills, experience, education."
)

job_description_agent = Agent(
    name="JobDescriptionAgent",
    model_name="gemini-2.5-flash-lite",
    instruction="Parse the job description into JSON with title and required skills."
)

matching_agent = Agent(
    name="MatchingAgent",
    model_name="gemini-2.5-flash-lite",
    instruction="Compare resume JSON and job description JSON. Return match_score (0-100) and missing_skills list."
)
resume_improvement_agent = Agent(
    name="ResumeImprovementAgent",
    model_name="gemini-2.5-flash-lite",
    instruction="Provide 3-5 actionable suggestions to improve the resume JSON."
)
# Sample data
sample_resume = """
John Deo
Software Engineer
Email: john@example.com
Skills: Java, SQL 
Experience: 2 years at ABC Corp
Education: B.Tech Computer Science
"""

sample_jd = "Software Developer job posting requiring Python, Java, SQL skills."

# ✅ Run pipeline
extracted_text = resume_extraction_agent.run(sample_resume)
parsed_resume = resume_parser_agent.run(extracted_text)
parsed_jd = job_description_agent.run(sample_jd)
matching_result = matching_agent.run(f"RESUME:\n{parsed_resume}\n\nJD:\n{parsed_jd}")
improvements = resume_improvement_agent.run(parsed_resume)

# ✅ Clean Output
print("## 📄 Extracted Resume")
print(extracted_text)

print("\n## 🗂️ Parsed Resume (JSON)")
print(parsed_resume)

print("\n## 📑 Parsed Job Description (JSON)")
print(parsed_jd)

print("\n## 🎯 Matching Result")
print(matching_result)

print("\n## 🔧 Resume Improvement Suggestions")
print(improvements)
