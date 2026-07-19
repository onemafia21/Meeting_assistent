def generate_event(entities):
    return {
        "title": entities.get("task") or "General task",
        "assigned_to": entities.get("assigned_to") or "Unassigned",
        "date": entities.get("date") or "",
        "time": entities.get("time") or "09:00",
        "priority": entities.get("priority") or "Normal",
        "status": "created"
    }




"""
def generate_event(entities):
    date_value = entities.get("date")

    # Convert date object if needed
    if hasattr(date_value, "isoformat"):
        date_value = date_value.isoformat()

    return {
        "title": entities.get("task") or "General task",
        "assigned_to": entities.get("assigned_to") or entities.get("user") or "Unassigned",
        "date": date_value or "22 Jan 2026",
        "time": entities.get("time") or "09:00",
        "priority": entities.get("priority") or "Normal",
        "status": "created"
    }
"""