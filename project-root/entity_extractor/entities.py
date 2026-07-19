from ai_brain.gemini_client import extract_with_gemini
import json

def extract_multiple_tasks(text):

    raw = extract_with_gemini(text)

    try:
        return json.loads(raw)
    except:
        print("⚠️ Gemini JSON parsing failed")
        print(raw)
        return []
