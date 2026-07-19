def validate_task(task):

    # Must be dictionary
    if not isinstance(task, dict):
        return False

    # Task must exist
    if not task.get("task"):
        return False

    # Ignore question-like tasks
    if "?" in task["task"]:
        return False

    return True
