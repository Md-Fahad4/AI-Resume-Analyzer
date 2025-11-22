### Problem Statement -- the problem you're trying to solve, and why you think it's an important or interesting problem to solve

In today’s competitive job market, candidates face several challenges:

Unoptimized Resumes: Many resumes fail to pass through ATS (Applicant Tracking Systems) due to poor formatting, missing keywords, or inadequate skill representation.

Time-Consuming Manual Review: Evaluating resumes for skill coverage, experience, and relevance to a job posting takes hours for both candidates and recruiters.

Resume-Job Mismatch: Candidates often do not know which parts of their resume align with a job description, leading to missed opportunities.

Lack of Actionable Guidance: Even when a resume is reviewed, candidates rarely receive clear suggestions for improvement or skill enhancement.

### Why agents? -- Why are agents the right solution to this problem

Agents are ideal because they allow modular, specialized handling of each task: one extracts resume data, another parses it, a third matches it to job descriptions, and another suggests improvements. This separation of concerns ensures accuracy, scalability, and easy maintenance, while enabling the system to handle complex workflows automatically and intelligently.

### What you created -- What's the overall architecture? 

To solve these challenges, we designed specialized AI agents, each responsible for a specific step in the resume optimization workflow:

Resume Extraction Agent: Extracts structured information from resumes, even if poorly formatted or scanned.

Resume Parsing Agent: Converts extracted text into JSON for clear representation of skills, experience, and education.

Job Description Agent: Parses the job description to identify required skills and role expectations.

Matching Agent: Compares the candidate’s resume with the job description and computes a match score, highlighting missing skills.

Resume Improvement Agent: Provides actionable suggestions to optimize the resume, making it ATS-friendly and recruiter-ready.

### Demo -- Show your solution 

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

✅ [ResumeExtractionAgent] received input:

John Deo
Software Engineer
Email: john@example.com
Skills: Java, SQL 
Experience: 2 years at ABC Corp
Education: B.Tech Computer Science


✅ [ResumeParserAgent] received input:
Here are the key details extracted from the resume text:

*   **Name:** John Deo
*   **Title/Profession:** Software Engineer
*   **Contact:** john@example.com
*   **Skills:** Java, SQL
*   **Experience:** 2 years at ABC Corp
*   **Education:** B.Tech Computer Science

✅ [JobDescriptionAgent] received input:
Software Developer job posting requiring Python, Java, SQL skills.

✅ [MatchingAgent] received input:
RESUME:
```json
{
  "name": "John Deo",
  "email": "john@example.com",
  "skills": [
    "Java",
    "SQL"
  ],
  "experience": [
    {
      "title": "Software Engineer",
      "company": "ABC Corp",
      "duration": "2 years"
    }
  ],
  "education": [
    {
      "degree": "B.Tech",
      "major": "Computer Science"
    }
  ]
}
```

JD:
```json
{
  "title": "Software Developer",
  "required_skills": [
    "Python",
    "Java",
    "SQL"
  ]
}
```

✅ [ResumeImprovementAgent] received input:
```json
{
  "name": "John Deo",
  "email": "john@example.com",
  "skills": [
    "Java",
    "SQL"
  ],
  "experience": [
    {
      "title": "Software Engineer",
      "company": "ABC Corp",
      "duration": "2 years"
    }
  ],
  "education": [
    {
      "degree": "B.Tech",
      "major": "Computer Science"
    }
  ]
}
```

## 📄 Extracted Resume
Here are the key details extracted from the resume text:

*   **Name:** John Deo
*   **Title/Profession:** Software Engineer
*   **Contact:** john@example.com
*   **Skills:** Java, SQL
*   **Experience:** 2 years at ABC Corp
*   **Education:** B.Tech Computer Science

## 🗂️ Parsed Resume (JSON)
```json
{
  "name": "John Deo",
  "email": "john@example.com",
  "skills": [
    "Java",
    "SQL"
  ],
  "experience": [
    {
      "title": "Software Engineer",
      "company": "ABC Corp",
      "duration": "2 years"
    }
  ],
  "education": [
    {
      "degree": "B.Tech",
      "major": "Computer Science"
    }
  ]
}
```

## 📑 Parsed Job Description (JSON)
```json
{
  "title": "Software Developer",
  "required_skills": [
    "Python",
    "Java",
    "SQL"
  ]
}
```

## 🎯 Matching Result
```json
{
  "match_score": 66,
  "missing_skills": [
    "Python"
  ]
}
```

## 🔧 Resume Improvement Suggestions
Here are 3-5 actionable suggestions to improve the resume JSON, focusing on making it more comprehensive and useful:

1.  **Add a "summary" or "objective" field:**
    *   **Action:** Introduce a new top-level key, `"summary"`, and populate it with a concise, 2-3 sentence overview of John Deo's professional profile, highlighting key skills and career aspirations.
    *   **Why:** This provides a quick snapshot for recruiters to understand the candidate's overall fit and goals without having to parse through the entire document. It's a standard and expected element in most resumes.

    ```json
    {
      "name": "John Deo",
      "email": "john@example.com",
      "summary": "Highly motivated Software Engineer with 2 years of experience in Java and SQL development. Seeking to leverage strong problem-solving skills and a passion for building efficient software solutions in a challenging role.",
      "skills": [
        "Java",
        "SQL"
      ],
      "experience": [
        {
          "title": "Software Engineer",
          "company": "ABC Corp",
          "duration": "2 years"
        }
      ],
      "education": [
        {
          "degree": "B.Tech",
          "major": "Computer Science"
        }
      ]
    }
    ```

2.  **Enhance the "skills" section with proficiency levels or categories:**
    *   **Action:** Instead of a simple array of strings, transform the `"skills"` into an array of objects. Each object can include the skill name and an optional proficiency level (e.g., "Beginner", "Intermediate", "Advanced", "Expert") or a category (e.g., "Programming Languages", "Databases", "Tools").
    *   **Why:** This provides more granular information about the candidate's expertise. Recruiters can quickly identify candidates with specific skill levels required for a role.

    ```json
    {
      "name": "John Deo",
      "email": "john@example.com",
      "summary": "Highly motivated Software Engineer with 2 years of experience in Java and SQL development. Seeking to leverage strong problem-solving skills and a passion for building efficient software solutions in a challenging role.",
      "skills": [
        { "name": "Java", "proficiency": "Advanced" },
        { "name": "SQL", "proficiency": "Intermediate" }
      ],
      "experience": [
        {
          "title": "Software Engineer",
          "company": "ABC Corp",
          "duration": "2 years"
        }
      ],
      "education": [
        {
          "degree": "B.Tech",
          "major": "Computer Science"
        }
      ]
    }
    ```
    *   **Alternative (Categorization):**
    ```json
    {
      "name": "John Deo",
      "email": "john@example.com",
      "summary": "Highly motivated Software Engineer with 2 years of experience in Java and SQL development. Seeking to leverage strong problem-solving skills and a passion for building efficient software solutions in a challenging role.",
      "skills": {
        "programming_languages": ["Java"],
        "databases": ["SQL"]
      },
      "experience": [
        {
          "title": "Software Engineer",
          "company": "ABC Corp",
          "duration": "2 years"
        }
      ],
      "education": [
        {
          "degree": "B.Tech",
          "major": "Computer Science"
        }
      ]
    }
    ```

3.  **Expand the "experience" objects with more detail:**
    *   **Action:** For each experience entry, add fields like `"description"` (a bulleted list of accomplishments and responsibilities), `"startDate"` and `"endDate"` (or `"duration"` in a more structured format like `{"years": 2, "months": 0}`), and potentially `"location"`.
    *   **Why:** This is crucial for showcasing the impact and scope of the candidate's work. Generic titles are less informative than specific achievements and quantifiable results. Structured dates are also better for parsing and comparison.

    ```json
    {
      "name": "John Deo",
      "email": "john@example.com",
      "summary": "Highly motivated Software Engineer with 2 years of experience in Java and SQL development. Seeking to leverage strong problem-solving skills and a passion for building efficient software solutions in a challenging role.",
      "skills": [
        { "name": "Java", "proficiency": "Advanced" },
        { "name": "SQL", "proficiency": "Intermediate" }
      ],
      "experience": [
        {
          "title": "Software Engineer",
          "company": "ABC Corp",
          "startDate": "2022-01-01",
          "endDate": "2024-01-01",
          "location": "Anytown, USA",
          "description": [
            "Developed and maintained Java-based applications, improving performance by 15%.",
            "Designed and implemented SQL queries for data retrieval and manipulation, ensuring data integrity.",
            "Collaborated with cross-functional teams to define, design, and ship new features."
          ]
        }
      ],
      "education": [
        {
          "degree": "B.Tech",
          "major": "Computer Science"
        }
      ]
    }
    ```

4.  **Add a "projects" section:**
    *   **Action:** Introduce a new top-level key, `"projects"`, which would be an array of objects. Each project object could include `"name"`, `"description"`, `"technologies_used"`, and a `"link"` (e.g., to GitHub).
    *   **Why:** This is particularly valuable for demonstrating practical application of skills, especially for entry-level candidates or those looking to showcase personal initiatives.

    ```json
    {
      "name": "John Deo",
      "email": "john@example.com",
      "summary": "Highly motivated Software Engineer with 2 years of experience in Java and SQL development. Seeking to leverage strong problem-solving skills and a passion for building efficient software solutions in a challenging role.",
      "skills": [
        { "name": "Java", "proficiency": "Advanced" },
        { "name": "SQL", "proficiency": "Intermediate" }
      ],
      "experience": [
        {
          "title": "Software Engineer",
          "company": "ABC Corp",
          "startDate": "2022-01-01",
          "endDate": "2024-01-01",
          "location": "Anytown, USA",
          "description": [
            "Developed and maintained Java-based applications, improving performance by 15%.",
            "Designed and implemented SQL queries for data retrieval and manipulation, ensuring data integrity.",
            "Collaborated with cross-functional teams to define, design, and ship new features."
          ]
        }
      ],
      "education": [
        {
          "degree": "B.Tech",
          "major": "Computer Science"
        }
      ],
      "projects": [
        {
          "name": "Personal Portfolio Website",
          "description": "Developed a responsive personal portfolio website to showcase projects and skills.",
          "technologies_used": ["HTML", "CSS", "JavaScript"],
          "link": "https://github.com/johndeo/portfolio"
        }
      ]
    }
### The Build -- How you created it, what tools or technologies you used.

The build uses Python with a modular multi-agent architecture. Each agent leverages Google Gemini LLM for reasoning:

ResumeExtractionAgent – extracts key details from resume text.

ResumeParserAgent – converts extracted text into structured JSON.

JobDescriptionAgent – parses job descriptions into JSON.

MatchingAgent – compares resume and job description to calculate match score and missing skills.

ResumeImprovementAgent – provides actionable suggestions to improve resumes.


### If I had more time, this is what I'd do
Add PDF upload, GUI, advanced skill scoring, project section, analytics.
