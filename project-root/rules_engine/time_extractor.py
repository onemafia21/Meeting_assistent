import re
from datetime import datetime, time

def extract_time(text):
    text = text.lower()

    # Explicit time like 5 pm, 11 am
    match = re.search(r"(\d{1,2})(?::(\d{2}))?\s*(am|pm)", text)
    if match:
        hour = int(match.group(1))
        minute = int(match.group(2)) if match.group(2) else 0
        period = match.group(3)

        if period == "pm" and hour != 12:
            hour += 12
        if period == "am" and hour == 12:
            hour = 0

        return time(hour, minute)

    # Time-of-day words
    if "morning" in text:
        return time(9, 0)
    if "afternoon" in text:
        return time(14, 0)
    if "evening" in text:
        return time(18, 0)
    if "night" in text:
        return time(21, 0)

    return None
