"""
JARVIS - Simple Voice Assistant for Windows
=============================================

WHAT THIS DOES:
Listens to your voice, understands basic commands, and controls your PC
(opens apps, searches the web, tells the time, shuts down, etc.) It talks
back to you too.

SETUP (run these once in Command Prompt / PowerShell):
--------------------------------------------------------
pip install SpeechRecognition pyttsx3 pyaudio pywhatkit psutil

Note: pyaudio can be annoying to install on Windows. If "pip install pyaudio"
fails, download the matching .whl from:
https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
and install it with: pip install <downloaded_file>.whl

HOW TO RUN:
--------------------------------------------------------
python jarvis.py

Then just talk. Say "jarvis exit" or "jarvis stop" to quit.

HOW TO ADD YOUR OWN COMMANDS:
--------------------------------------------------------
Scroll down to the COMMANDS section below and add a new "elif" block,
following the same pattern as the existing ones.
"""

import speech_recognition as sr
import pyttsx3
import os
import subprocess
import webbrowser
import datetime
import sys

# ---------------------------------------------------------------
# SETUP: text-to-speech
# NOTE: On Windows, reusing one pyttsx3 engine object across multiple
# say()+runAndWait() calls often breaks after the first call — it
# looks like it worked (no error) but no sound plays. The reliable
# fix is to create a fresh engine every time you speak.
# ---------------------------------------------------------------
def speak(text):
    print(f"JARVIS: {text}")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 175)
        voices = engine.getProperty('voices')
        if len(voices) > 1:
            engine.setProperty('voice', voices[1].id)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"(voice output failed: {e})")


# ---------------------------------------------------------------
# SETUP: speech recognition
# ---------------------------------------------------------------
recognizer = sr.Recognizer()


def listen():
    """Listens through the mic and returns what you said as lowercase text."""
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
        except sr.WaitTimeoutError:
            return ""

    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("I can't reach the speech service right now. Check your internet.")
        return ""


# ---------------------------------------------------------------
# APP PATHS - Windows common apps. Add your own here if a program
# doesn't open, e.g. "spotify": "C:\\Users\\YOU\\AppData\\Roaming\\Spotify\\Spotify.exe"
# ---------------------------------------------------------------
APPS = {
    "chrome": "chrome",
    "notepad": "notepad",
    "calculator": "calc",
    "file explorer": "explorer",
    "files": "explorer",
    "paint": "mspaint",
    "word": "winword",
    "excel": "excel",
    "task manager": "taskmgr",
    "cmd": "cmd",
    "command prompt": "cmd",
    "settings": "ms-settings:",
    "whatsapp": "whatsapp",
}


def open_app(name):
    # Chrome is often not registered on Windows' PATH, so if the plain
    # "chrome" command fails, try the common install locations directly.
    if name == "chrome":
        chrome_paths = [
            "chrome",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
        ]
        for path in chrome_paths:
            try:
                subprocess.Popen(path)
                speak("Opening Chrome")
                return
            except Exception:
                continue
        speak("I couldn't find Chrome installed. If it's in a custom location, "
              "add the full path to the chrome_paths list in the code.")
        return

    # WhatsApp: most people have the Microsoft Store version, which isn't a
    # normal .exe on PATH — it's launched via its registered "whatsapp:" link,
    # same as clicking a WhatsApp link in a browser. Standalone installs fall
    # back to the AppData path below.
    if name == "whatsapp":
        try:
            os.startfile("whatsapp:")
            speak("Opening WhatsApp")
            return
        except Exception:
            pass
        try:
            subprocess.Popen(os.path.expandvars(r"%LOCALAPPDATA%\WhatsApp\WhatsApp.exe"))
            speak("Opening WhatsApp")
            return
        except Exception:
            speak("I couldn't find WhatsApp installed. If it's in a custom location, "
                  "add the full path to the code.")
            return

    try:
        if name == "settings":
            os.startfile("ms-settings:")
        else:
            subprocess.Popen(name)
        speak(f"Opening {name}")
    except Exception:
        speak(f"I couldn't find that program. You may need to add its path.")


def close_active_window():
    # Uses a small Windows trick: Alt+F4 via keyboard lib fallback,
    # or you can install pygetwindow/pyautogui for more control.
    try:
        import pyautogui
        pyautogui.hotkey('alt', 'f4')
        speak("Closing that window")
    except ImportError:
        speak("Install pyautogui for window control: pip install pyautogui")


# ---------------------------------------------------------------
# MAIN COMMAND LOOP
# ---------------------------------------------------------------
def process_command(command):
    if command == "":
        return True  # keep listening, didn't catch anything

    # ---- EXIT ----
    if "exit" in command or "stop" in command or "quit" in command:
        speak("Goodbye.")
        return False

    # ---- GREETING ----
    if "hi jarvis" in command or "hello jarvis" in command or "hey jarvis" in command:
        speak("Yes? I'm listening.")
        return True

    # ---- OPEN APPS ----
    # Matches loosely: "open chrome", "open google chrome", "launch chrome"
    # all work because we just check the app name is somewhere in the command,
    # alongside an "open"/"launch"/"start" word.
    if "open" in command or "launch" in command or "start" in command:
        for app_name, exe in APPS.items():
            if app_name in command:
                open_app(exe)
                return True

    # ---- CLOSE WINDOW ----
    if "close this" in command or "close window" in command:
        close_active_window()
        return True

    # ---- CLOSE ALL TABS (browser) ----
    if "close all tabs" in command:
        try:
            import pyautogui
            pyautogui.hotkey('ctrl', 'shift', 'w')  # closes the whole browser window/all tabs
            speak("Closing all tabs")
        except ImportError:
            speak("Install pyautogui for this: pip install pyautogui")
        return True

    # ---- WEB SEARCH ----
    if command.startswith("search for") or command.startswith("google"):
        query = command.replace("search for", "").replace("google", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        speak(f"Searching for {query}")
        return True

    # ---- RICKROLL (before the generic YouTube command so it takes priority) ----
    if "rick" in command and "play" in command:
        webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        speak("Never gonna give you up.")
        return True

    # ---- YOUTUBE ----
    if "play" in command and "on youtube" in command:
        query = command.replace("play", "").replace("on youtube", "").strip()
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        speak(f"Playing {query} on YouTube")
        return True

    # ---- TIME ----
    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"It's {now}")
        return True

    # ---- DATE ----
    if "date" in command or "today" in command:
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        speak(f"Today is {today}")
        return True

    # ---- SHUTDOWN / RESTART (careful, these are real) ----
    if "shutdown" in command or "shut down" in command:
        speak("Shutting down in 10 seconds. Say jarvis cancel to stop.")
        os.system("shutdown /s /t 10")
        return True

    if "cancel shutdown" in command or "jarvis cancel" in command:
        os.system("shutdown /a")
        speak("Shutdown cancelled.")
        return True

    if "restart" in command and "computer" in command:
        speak("Restarting in 10 seconds.")
        os.system("shutdown /r /t 10")
        return True

    # ---- LOCK PC ----
    if "lock" in command and ("pc" in command or "computer" in command):
        os.system("rundll32.exe user32.dll,LockWorkStation")
        speak("Locking the computer")
        return True

    # ---- FALLBACK ----
    speak("I didn't understand that command yet. You can add it in the code.")
    return True


# ---------------------------------------------------------------
# ENTRY POINT
# ---------------------------------------------------------------
if __name__ == "__main__":
    speak("Hey Megul, Jarvis here. How can I assist you?")
    running = True
    while running:
        command = listen()
        running = process_command(command)

    sys.exit(0)
