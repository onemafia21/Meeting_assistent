from datetime import datetime

def notify(event):
    date_str = event["date"]
    time_str = event.get("time", "09:00")

    try:
        dt = datetime.fromisoformat(date_str)
        formatted = dt.strftime("%d %b %Y")
    except:
        formatted = date_str

    print(
        f"🔔 [{event['priority']}] "
        f"{event['assigned_to']} → {event['title']} "
        f"on {formatted} at {time_str}"
    )
