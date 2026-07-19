import json
import os

BASE_DIR = os.path.dirname(__file__)
FILE = os.path.join(BASE_DIR, "events.json")

def add_event(event):
    try:
        with open(FILE, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(event)

    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

    print("📆 Event added to calendar")
