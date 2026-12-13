import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Copy .env.example to .env and add your key.")

client = genai.Client(api_key=api_key)

def analyze_file(filename: str, content: str) -> dict:
    prompt = f"""
    Analyze this file and return a JSON object with exactly two keys:
    - "category": One broad folder name (e.g., Finance, Study, Personal, Work, Code).
    - "new_name": A clean, descriptive snake_case filename WITHOUT extension (e.g., electricity_bill_nov, dbms_unit2_notes).

    Current filename: {filename}
    Content snippet:
    {content}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )
    return json.loads(response.text)