'''from google import genai

client = genai.Client(api_key="AIzaSyC5kzdheojZ2nRbEzgKL_bitHFTYYshBuw")

SYSTEM_PROMPT = """
Extract task assignments from meeting transcript.
Return JSON array only.

Example:
[
 {
  "task": "",
  "assigned_to": "",
  "date": "",
  "time": ""
 }
]
"""

def extract_with_gemini(transcript):


    response = client.models.generate_content(
        model="gemini-2.0-flash-lite",
        contents=SYSTEM_PROMPT + "\n\nMeeting:\n" + transcript
    )

    return response.text
'''
from google import genai

client = genai.Client(api_key="AIzaSyC5kzdheojZ2nRbEzgKL_bitHFTYYshBuw")

def extract_with_gemini(text):

    prompt = f"""
    Extract all actionable tasks from the following meeting transcript.

    Return output in JSON format like:
    [
      {{
        "task": "...",
        "assigned_to": "...",
        "deadline": "...",
        "type": "MANAGER_ASSIGNED_TASK or NORMAL_TASK"
      }}
    ]

    Transcript:
    {text}
    """

    response = client.models.generate_content(
        model="gemini-2.0-flash",   # 🔥 FIXED MODEL
        contents=prompt
    )

    return response.text