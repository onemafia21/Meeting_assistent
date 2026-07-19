from ai_brain.qwen_client import ask_qwen

def validate_task(task):
    prompt = f"""
Check if this is a REAL new actionable task.

INVALID if:
- Task is empty
- Task refers to old work
- Task is a question
- Task is status talk
- Task has no action

VALID only if it requires future action.

Task:
{task}

Reply VALID or INVALID
"""
    res = ask_qwen(prompt)
    return "VALID" in res.upper()
