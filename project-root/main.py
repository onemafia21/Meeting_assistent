import speech_recognition as sr
from audio.capture import capture_full_meeting
from stt.stt_engine import meeting_speech_to_text

from entity_extractor.entities import extract_multiple_tasks
from ai_brain.auto_corrector import auto_correct_task
from ai_brain.local_validator import validate_task
from ai_brain.date_resolver import resolve_date

from generator import generate_event
from my_calendar.calendar import add_event
from notifications.notify import notify


def main():

    print("🚀 Meeting Assistant Started (Full Meeting Mode)")

    r = sr.Recognizer()

    # 🎤 Capture meeting audio
    print("🎤 Recording meeting...")
    audio_chunks = capture_full_meeting()

    # 🧠 Convert speech to text
    print("🧠 Converting meeting audio to text...")
    full_text = meeting_speech_to_text(r, audio_chunks)

    print("\n📝 Full Meeting Transcript:")
    print(full_text)

    # 🔵 Gemini Extraction
    print("\n🧠 Extracting multiple tasks using Gemini...")
    tasks = extract_multiple_tasks(full_text)

    if not tasks:
        print("❌ No tasks found")
        return

    for task in tasks:

        print("\n➡️ Raw extracted task:", task)

        # 🟡 Auto-correct AI output
        corrected = auto_correct_task(task)

        print("🔧 After auto-correct:", corrected)

        # 🟢 Local validator safety check
        if not validate_task(corrected):
            print("❌ Rejected by validator")
            continue

        # 🧩 Resolve natural language dates
        corrected["date"] = resolve_date(corrected.get("date"))

        print("✅ Final task:", corrected)

        # 📅 Generate event
        event = generate_event(corrected)

        # Save + Notify
        add_event(event)
        notify(event)

    print("\n✅ Meeting Processing Completed")


if __name__ == "__main__":
    main()
