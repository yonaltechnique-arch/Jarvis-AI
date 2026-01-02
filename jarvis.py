import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import os

# ---------------- SETUP ----------------
engine = pyttsx3.init('sapi5')
engine.setProperty('rate', 160)

sleeping = False

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            return ""

    try:
        command = r.recognize_google(audio).lower()
        print("You said:", command)
        return command
    except:
        return ""

# ---------------- MAIN LOOP ----------------
speak("Jarvis is ready")

while True:
    command = listen()

    if command == "":
        continue

    # -------- SLEEP MODE --------
    if sleeping:
        if "wake" in command or "hey jarvis" in command:
            sleeping = False
            speak("I am awake")
        else:
            continue

    # -------- COMMANDS --------
    if "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is " + current_time)

    elif "date" in command:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        speak("Today's date is " + today)

    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    elif "notepad" in command:
        speak("Opening Notepad")
        os.system("start notepad")

    elif "sleep" in command:
        sleeping = True
        speak("Going to sleep")

    elif "stop" in command or "exit" in command:
        speak("Goodbye")
        break

    else:
        speak("I did not understand that")
