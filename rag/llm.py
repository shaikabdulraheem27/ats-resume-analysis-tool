
import os
from dotenv import load_dotenv
from groq import Groq
import json
import re

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def analyze_resume(jd, relevant_text):
    prompt = f"""
    You are an ATS resume evaluator.

    Analyze the candidate's resume against the job description.

    JOB DESCRIPTION:
    {jd}

    RELEVANT RESUME INFORMATION:
    {relevant_text}

    Evaluate the following:
    1. Skills and qualifications that match the job description.
    2. Required skills that are missing from the provided resume information.
    3. An ATS compatibility score from 0 to 100.

    Rules:
    - Base your analysis only on the provided information.
    - Do not invent skills, qualifications, or experience.
    - Distinguish between skills that are genuinely missing and skills
      that cannot be verified from the available information.
    - Return ONLY valid JSON in this exact structure:

    {{
        "ats_score": 75,
        "matched_skills": ["Python", "SQL"],
        "missing_skills": ["Django", "Docker"]
    }}
        """

    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0,
        max_completion_tokens=2048,
        reasoning_effort="low",

    )
    response = completion.choices[0].message.content

    # Remove Markdown code fences
    response = re.sub(r"^```json\s*|\s*```$", "", response.strip())

    # Convert JSON string into a Python dictionary
    return json.loads(response)

    
