def detect_priority(text):
    text = text.lower()

    if any(word in text for word in ["urgent", "asap", "immediate", "immediately"]):
        return "Urgent"

    if "today" in text or "tomorrow" in text:
        return "High"

    return "Normal"
