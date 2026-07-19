# 🎙️ AI Meeting Task Assistant (Custom Calendar – No Google API)

An AI-powered meeting assistant that listens to live audio, converts speech to text, extracts task assignments from natural conversation, and stores them in a **custom-built calendar system** with priority-based notifications.

This project does **NOT** use Google Calendar or Google APIs.

---

## 🚀 Features

- 🎤 Live microphone audio capture
- 🧠 Speech-to-text conversion
- ✂️ NLP-based sentence and task splitting
- 👤 Person-aware task assignment
- 📅 Date extraction with context memory
- 🔥 Priority detection (Urgent / High / Normal)
- 📆 Custom calendar storage (JSON-based)
- 🔔 Notification trigger system
- 🧹 Robust handling of noisy speech-to-text output

---

## 🧠 Example Input (Spoken)

Rahul complete your task of audio capturing till tomorrow on urgent basis
and Shruti try to do presentation till Monday

shell
Copy code

### ✅ Output

[Urgent] Rahul → audio capturing → 10 Jan 2026
[Normal] Shruti → presentation → 13 Jan 2026

yaml
Copy code

---

## 📂 Project Structure

project-root/
│
├── audio/
│ └── capture.py
│
├── stt/
│ └── stt_engine.py
│
├── intent_detector/
│ └── intent.py
│
├── entity_extractor/
│ └── entities.py
│
├── rules_engine/
│ ├── validator.py
│ └── priority.py
│
├── nlp_utils/
│ └── splitter.py
│
├── my_calendar/
│ ├── calendar.py
│ └── events.json
│
├── notifications/
│ └── notify.py
│
├── generator.py
├── main.py
├── requirements.txt
└── README.md

yaml
Copy code

---

## ⚙️ Installation & Setup

### 1️⃣ Clone / Open Project
```bash
cd project-root
2️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
3️⃣ Download NLP model
bash
Copy code
python -m spacy download en_core_web_sm
▶️ Run the Project
bash
Copy code
python main.py
You will see:

css
Copy code
🎤 Listening... speak NOW
Speak clearly into your microphone.

🔔 Priority Rules
Keyword Detected	Priority
urgent, asap	🔴 Urgent
today, tomorrow	🟠 High
otherwise	🟢 Normal

📆 Calendar Storage
All tasks are stored locally in:

bash
Copy code
my_calendar/events.json
Example:

json
Copy code
{
  "title": "audio capturing",
  "assigned_to": "Rahul",
  "date": "2026-01-10T09:00:00",
  "priority": "Urgent",
  "status": "created"
}