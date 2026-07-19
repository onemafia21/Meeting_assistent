Meeting Assistant
A Python-based application designed to streamline remote collaboration by capturing, processing, and analyzing live meeting audio in real time.

🚀 Features
Real-Time Audio Capture: Smoothly intercepts and records audio feeds from live video meetings.

Media Pipeline Processing: Optimized backend architecture designed to handle live media streams efficiently.

Static Frontend UI: Clean, intuitive interface for managing sessions, viewing statuses, and accessing meeting insights.

📂 Repository Structure
Plaintext
Meeting_assistent/
├── frontend/          # Web-based UI files (HTML/CSS/JavaScript)
├── project-root/      # Backend application logic and core Python files
└── README.md          # Project documentation
🛠️ Prerequisites
Before setting up the project, ensure you have the following installed:

Python 3.8 or higher

pip (Python package installer)

Virtual environment tool (optional but recommended)

⚙️ Installation & Setup
Clone the Repository

Bash
git clone https://github.com/onemafia21/Meeting_assistent.git
cd Meeting_assistent
Set Up a Virtual Environment

Bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
Install Dependencies
(Note: Ensure your dependencies are listed in a requirements.txt file inside project-root)

Bash
pip install -r project-root/requirements.txt
💻 Usage
Launch the Backend Service
Navigate to the core directory and run the main entry point:

Bash
cd project-root
python main.py
Open the Interface
Open the index.html file inside the frontend/ folder in your preferred web browser to interact with the application.

🛠️ Built With
Python: Core backend and audio processing pipeline logic.

HTML5 / CSS3 / JavaScript: Frontend interface.
