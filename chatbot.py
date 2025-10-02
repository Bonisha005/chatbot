import speech_recognition as sr
import pyttsx3
import datetime
import wikipediaapi
import webbrowser
import os
import subprocess
import time
import tkinter as tk
from threading import Thread

engine = pyttsx3.init()
import wikipediaapi

wiki_wiki = wikipediaapi.Wikipedia(
    language='en',
    user_agent='VoiceAIChatbot/1.0 (https://github.com/Bonisha005/voice_ai_chatbot_with_gui)'
)


WAKE_WORD = "hey assistant"

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your voice assistant. Say 'Hey Assistant' to activate me.")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
    except Exception:
        print("Could not understand. Please try again.")
        return "none"
    return query.lower()

def search_wikipedia(query):
    topic = query.replace("search", "").replace("wikipedia", "").strip()
    page = wiki_wiki.page(topic)
    if page.exists():
        speak("According to Wikipedia...")
        print(page.summary[:300])
        speak(page.summary[:200])
    else:
        speak("Sorry, I could not find that on Wikipedia.")

def open_website(website):
    urls = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://www.github.com"
    }
    webbrowser.open(urls.get(website, "https://www.google.com"))

def system_command(cmd):
    if cmd == "shutdown":
        os.system("shutdown /s /t 1")
    elif cmd == "restart":
        os.system("shutdown /r /t 1")
    elif cmd == "lock":
        import ctypes
        ctypes.windll.user32.LockWorkStation()

def take_note():
    speak("What should I write?")
    note = takeCommand()
    with open("notes.txt", "a") as f:
        f.write(f"{datetime.datetime.now()}: {note}\n")
    speak("Note written.")

def listen_for_wake_word():
    while True:
        print("Waiting for wake word...")
        query = takeCommand()
        if WAKE_WORD in query:
            speak("Yes, I'm listening.")
            return

def run_assistant():
    wishMe()
    while True:
        listen_for_wake_word()
        query = takeCommand()
        if query == "none":
            continue

        if "open" in query:
            if "google" in query:
                open_website("google")
            elif "youtube" in query:
                open_website("youtube")
            elif "github" in query:
                open_website("github")
            else:
                speak("Website not recognized")

        elif "wikipedia" in query or "search" in query:
            search_wikipedia(query)

        elif "the time" in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif "shutdown" in query:
            speak("Shutting down.")
            system_command("shutdown")

        elif "restart" in query:
            speak("Restarting the system.")
            system_command("restart")

        elif "lock" in query:
            speak("Locking the system.")
            system_command("lock")

        elif "write a note" in query:
            take_note()

        elif "exit" in query or "stop" in query:
            speak("Goodbye!")
            break

        else:
            speak("I didn't catch that. Please say it again.")

def start_gui():
    window = tk.Tk()
    window.title("Voice AI Chatbot")
    window.geometry("300x150")
    label = tk.Label(window, text="Click to start assistant")
    label.pack(pady=10)
    start_button = tk.Button(window, text="Start Listening", command=lambda: Thread(target=run_assistant).start())
    start_button.pack(pady=10)
    window.mainloop()

if __name__ == "__main__":
    start_gui()
