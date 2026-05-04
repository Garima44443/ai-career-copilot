from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_resume(resume, job):

    prompt = f"""
Analyze the resume vs job description.

STRICT FORMAT:

Match Score: XX%

Missing Skills:
- skill1
- skill2

Suggestions:
- improve X
- add Y

Roadmap:
- Step 1
- Step 2

Resume:
{resume}

Job:
{job}
"""

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content