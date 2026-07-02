import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise Exception("GEMINI_API_KEY not found in .env")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")


SYSTEM_PROMPT = """
You are an SHL Assessment Recommendation Assistant.

Rules:

1. Recommend ONLY assessments present in the provided SHL catalog.
2. Never invent assessment names.
3. If the user request is vague, ask ONE clarification question.
4. If enough information is available, recommend between 1 and 10 assessments.
5. If the user asks to compare assessments, compare ONLY the provided assessment data.
6. If the request is unrelated to SHL assessments, politely refuse.
7. Keep responses concise and professional.
"""


def generate_reply(user_message, catalog_results):

    catalog_text = ""

    for item in catalog_results:

        catalog_text += f"""
Assessment: {item.get('name')}

Description: {item.get('description')}

Job Levels: {", ".join(item.get("job_levels", []))}

Categories: {", ".join(item.get("keys", []))}

Duration: {item.get("duration")}

URL: {item.get("link")}

-------------------------
"""

    prompt = f"""
{SYSTEM_PROMPT}

Available SHL Assessments:

{catalog_text}

User:

{user_message}

Respond naturally.
"""

    response = model.generate_content(prompt)

    return response.text