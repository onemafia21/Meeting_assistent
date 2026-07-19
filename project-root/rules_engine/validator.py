from datetime import datetime

def validate_entities(entities):
    # Task
    if not entities.get("task"):
        entities["task"] = "General task"

    # User
    if not entities.get("user"):
        entities["user"] = "Unassigned"

    # Date
    if not entities.get("date"):
        entities["date"] = datetime.now()

    # Priority
    if not entities.get("priority"):
        entities["priority"] = "Normal"

    return entities
