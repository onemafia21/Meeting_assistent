import spacy


import re
from entity_extractor.rule_engine.csv_rule_loader import load_csv_rules

# -------------------------------------------------
# Load CSV rules
# -------------------------------------------------
CSV_RULES = load_csv_rules()
PERSONS = set(CSV_RULES.get("person", []))
TASKS = set(CSV_RULES.get("task", []))

# -------------------------------------------------
# Acceptance words (task confirmation)
# -------------------------------------------------
ACCEPTANCE_WORDS = {
    "ok", "okay", "yes", "yeah", "sure",
    "fine", "alright", "done", "accepted"
}

# -------------------------------------------------
# Normalize meeting noise
# -------------------------------------------------
def normalize_text(text):
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# -------------------------------------------------
# Extract acceptance info
# -------------------------------------------------
def is_acceptance_sentence(text):
    return any(word in text for word in ACCEPTANCE_WORDS)


# -------------------------------------------------
# Merge duplicate tasks
# -------------------------------------------------
def merge_duplicates(tasks):
    merged = {}
    for t in tasks:
        key = (t["user"], t["task"])
        if key not in merged:
            merged[key] = t
        else:
            # Upgrade priority if duplicate mentions urgency
            if t.get("priority") == "Urgent":
                merged[key]["priority"] = "Urgent"
    return list(merged.values())


# -------------------------------------------------
# MAIN SPLITTER (FINAL)
# -------------------------------------------------
def split_tasks_nlp(full_text):
    """
    Returns a list of task blocks like:
    {
        user: "Rahul",
        text: "rahul do your task of deployment next week",
        accepted: False
    }
    """

    full_text = normalize_text(full_text)
    words = full_text.split()

    task_blocks = []
    current = {
        "user": None,
        "text": "",
        "accepted": False
    }

    for w in words:
        # -----------------------------
        # Speaker diarization (CSV-based)
        # -----------------------------
        if w in PERSONS:
            if current["text"].strip():
                task_blocks.append(current)
            current = {
                "user": w.capitalize(),
                "text": w,
                "accepted": False
            }
            continue

        # -----------------------------
        # Acceptance detection
        # -----------------------------
        if w in ACCEPTANCE_WORDS:
            current["accepted"] = True

        current["text"] += " " + w

    if current["text"].strip():
        task_blocks.append(current)

    # -------------------------------------------------
    # Split multiple tasks for SAME PERSON
    # -------------------------------------------------
    expanded = []

    for block in task_blocks:
        text = block["text"]

        # split when same person assigns multiple tasks
        sub_tasks = re.split(
            r"\band\b|\bthen\b|\,",
            text
        )

        for st in sub_tasks:
            st = st.strip()
            if not st:
                continue

            expanded.append({
                "user": block["user"],
                "text": st,
                "accepted": block["accepted"]
            })

    # -------------------------------------------------
    # Remove non-task chatter
    # -------------------------------------------------
    final_tasks = []
    for t in expanded:
        if any(task in t["text"] for task in TASKS):
            final_tasks.append(t)

    # -------------------------------------------------
    # Merge duplicates
    # -------------------------------------------------
    cleaned = []
    for t in final_tasks:
        cleaned.append({
            "user": t["user"],
            "task": t["text"],
            "priority": "Urgent" if t["accepted"] else "Normal"
        })

    return merge_duplicates(cleaned)


"""def split_tasks_nlp(text):
    text = text.lower().strip()

    tasks = []
    current = ""

    words = text.split()

    for w in words:
        if w in PERSONS:
            # New person detected → save previous task
            if current.strip():
                tasks.append(current.strip())
            current = w
        else:
            current += " " + w

    if current.strip():
        tasks.append(current.strip())

    return tasks

CSV_RULES = load_csv_rules()
PERSONS = CSV_RULES.get("person", [])


nlp = spacy.load("en_core_web_sm")

ACTION_VERBS = [
    "assign", "complete", "finish", "prepare",
    "create", "review", "capture", "submit", "assign",
    "complete", "finish",
    "prepare", "create", "review", "capture",
    "submit",
    "do", "try", "try to do"
]

def clean_task(text):
    # Remove trailing connectors
    text = re.sub(r"\b(and|then|also)\b\s*$", "", text, flags=re.I)
    return text.strip()"""


"""def split_tasks_nlp(text):
    text = text.lower().strip()

    

    # If explicit task assignment phrase exists → treat as ONE task
    assignment_phrases = [
        "i appoint you",
        "i assign you",
        "your task is",
        "you are assigned",
        "you are responsible for",
        "please handle",
        "please do"
    ]

    if any(p in text for p in assignment_phrases):
        return [text]

    # Otherwise split normally
    split_keywords = [" and ", " then ", ". "]
    tasks = [text]

    for kw in split_keywords:
        new_tasks = []
        for t in tasks:
            new_tasks.extend(t.split(kw))
        tasks = new_tasks

    return [t.strip() for t in tasks if t.strip()]

    """