try:
    from ai_brain.qwen_client import ask_qwen
except ModuleNotFoundError:
    ask_qwen = None

from ai_brain.gemini_client import extract_with_gemini

INTENT_PROMPT = """
You are an AI that detects ONLY NEW task assignments in meetings.

Return TASK_ASSIGNMENT only if:
- Someone is assigning NEW work to a person
- It includes an action to be done in the future

Return NORMAL_TALK if:
- Talking about old tasks
- Asking about progress
- Status updates
- Questions
- Discussions
- Complaints
- Past work

Sentence:
"{text}"

Reply ONLY with: TASK_ASSIGNMENT or NORMAL_TALK
"""

def detect_intent(text):
    prompt = INTENT_PROMPT.format(text=text)

    if ask_qwen is not None:
        response = ask_qwen(prompt)
        return "TASK_ASSIGNMENT" in response.upper()

    # Fallback path when qwen client is unavailable.
    try:
        response = extract_with_gemini(prompt)
        upper = response.upper()
        if "TASK_ASSIGNMENT" in upper:
            return True
        if "NORMAL_TALK" in upper:
            return False
    except Exception:
        pass

    # Final local fallback keeps behavior deterministic without remote model coupling.
    lowered = text.lower()
    task_words = [
        "assign", "assigned", "please", "complete", "finish", "prepare",
        "create", "review", "submit", "handle", "responsible", "task",
    ]
    return any(word in lowered for word in task_words)



"""def detect_intent(text):
    text = text.lower()

    # Strong task signals
    task_verbs = [
        "assign", "complete", "finish", "prepare",
        "create", "review", "capture", "submit", "do", "assign", "complete", "finish",
        "prepare", "create", "review",
        "capture", "submit",
        "do", "try","do", "did",
        "fix", "fixed",
        "handle", "handled",
        "prepare", "prepared",
        "create", "created",
        "complete", "completed",
        "work", "worked",
    ]
    task_assignment_phrases = [
        "i appoint you",
        "i assign you",
        "your task is",
        "you are responsible for",
        "please handle",
        "please do",
        "task of"
    ]
    # Weak but important task indicators
    task_indicators = [
          "task of",
        "responsible for",
        "work on",
        "handle","task", "work", "responsibility", "job"
    ]
    task_objects = [
        "task", "issue", "bug",
        "deployment", "development",
        "report", "presentation", "audio"
    ]
    # If action verb exists → task
    if any(v in text for v in task_verbs):
        return True

    # If sentence talks about a "task" + object → task
    if any(t in text for t in task_indicators):
        return True
    
    if any(p in text for p in task_assignment_phrases):
        return True
    
    if any(o in text for o in task_objects):
        return True
    return False
    """
