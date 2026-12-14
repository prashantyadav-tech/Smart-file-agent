import os
import json
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Copy .env.example to .env and add your key.")

client = genai.Client(api_key=api_key)

# Gemini free tier has a requests-per-minute limit. Keep calls at about
# 12 per minute to leave a safety margin below the 15 RPM limit.
_last_request_time = 0.0
_REQUEST_INTERVAL_SECONDS = 5.0


def analyze_file(filename: str, content: str) -> dict:
    global _last_request_time

    prompt = f"""
    Analyze this file and return a JSON object with exactly two keys:
    - "category": One broad folder name (e.g., Finance, Study, Personal, Work, Code).
    - "new_name": A clean, descriptive snake_case filename WITHOUT extension (e.g., electricity_bill_nov, dbms_unit2_notes).

    Current filename: {filename}
    Content snippet:
    {content}
    """

    for attempt in range(3):
        # Space out requests so the free-tier per-minute limit is less likely
        # to be reached. This delay is applied before every attempt.
        elapsed = time.monotonic() - _last_request_time
        if elapsed < _REQUEST_INTERVAL_SECONDS:
            time.sleep(_REQUEST_INTERVAL_SECONDS - elapsed)

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(response_mime_type="application/json")
            )
            _last_request_time = time.monotonic()
            if not response.text:
                raise ValueError(f"Gemini returned an empty response for {filename}")
            return json.loads(response.text)
        except Exception as exc:
            _last_request_time = time.monotonic()
            error_text = str(exc)

            is_rate_limit = "429" in error_text or "RESOURCE_EXHAUSTED" in error_text
            is_server_busy = "503" in error_text or "UNAVAILABLE" in error_text

            if (is_rate_limit or is_server_busy) and attempt < 2:
                if is_rate_limit:
                    wait_seconds = 10 * (attempt + 1)
                    reason = "Rate limit reached"
                else:
                    wait_seconds = 5 * (2 ** attempt)
                    reason = "Gemini server is experiencing high demand"

                print(
                    f"[WAIT] {reason}. "
                    f"Retrying in {wait_seconds} seconds... "
                    f"(Attempt {attempt + 1}/3)"
                )
                time.sleep(wait_seconds)
                continue

            raise
