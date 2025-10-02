# Voice-Activated AI Chatbot

## Setup
1. Python 3.8+ required
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # on Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run:
```bash
python chatbot.py
```

## Features
- Voice input using `speech_recognition`
- Spoken responses using `pyttsx3`
- Wikipedia integration
- Open websites (Google, YouTube, etc.)
- System commands: shutdown, restart, lock
- Take and save notes
