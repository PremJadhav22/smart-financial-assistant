from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
import os

root = Path(__file__).resolve().parents[1]
dotenv_path = root / ".env"
load_dotenv(dotenv_path=dotenv_path)

GEMINI_ENABLED = os.getenv("GEMINI_ENABLED", "true").strip().lower() not in (
    "0",
    "false",
    "no",
    "off",
)

api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not api_key:
    raise EnvironmentError(
        "No Gemini API key found. Set GOOGLE_API_KEY or GEMINI_API_KEY in .env."
    )

if not GEMINI_ENABLED:
    def get_response(prompt):
        raise RuntimeError(
            "Gemini integration is disabled. Set GEMINI_ENABLED=true to enable it."
        )

else:
    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("models/gemini-2.5-flash")

    def get_response(prompt):
        try:
            response = model.generate_content(prompt)
            return response.text

        except Exception as e:
            message = str(e)
            if "403" in message or "denied" in message.lower():
                raise RuntimeError(
                    "Gemini project access denied. Check your project permissions and API access."
                ) from e
            raise RuntimeError(
                f"Gemini API request failed: {message}"
            ) from e