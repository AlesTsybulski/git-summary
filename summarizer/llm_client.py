import json
import google.generativeai as genai
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

PROMPT_TEMPLATE = """
You are an HR tech advisor. Analyze the following GitHub repository data and return a JSON object with:
- "tech_stack": list of technologies used
- "activity_level": one of "low", "medium", "high"
- "project_type": short label (e.g. "REST API", "CLI tool", "ML project")
- "summary_text": 3-5 sentence plain-English summary for a non-technical HR specialist
- "highlights": list of 3 notable things about this project

Repository data:
{repo_data}

Respond with valid JSON only, no markdown.
"""

def generate_summary(repo_data: dict) -> dict:
    prompt = PROMPT_TEMPLATE.format(repo_data=json.dumps(repo_data, indent=2))
    response = model.generate_content(prompt)
    text = response.text.strip()
    # Gemini sometimes wraps the output in ```json ... ``` fences
    if text.startswith("```"):
        text = text.split("\n", 1)[-1]          # drop the opening fence line
        text = text.rsplit("```", 1)[0].strip()  # drop the closing fence
    return json.loads(text)