import dateparser
from datetime import datetime

def resolve_date(date_text):
    if not date_text:
        return ""

    parsed = dateparser.parse(date_text)

    if parsed:
        return parsed.strftime("%d %B %Y")

    return date_text
