from ai_brain.gemini_client import extract_with_gemini
import json

def auto_correct_task(task_data):

    prompt = f"""
Improve this extracted task.

Rules:
- Fix unclear wording
- Ensure task is actionable
- Keep same JSON format

Task:
{task_data}

Return JSON ONLY:
{{
  "task": "",
  "assigned_to": "",
  "date": "",
  "time": ""
}}
"""

    raw = extract_with_gemini(prompt)

    try:
        return json.loads(raw)
    except:
        return task_data
