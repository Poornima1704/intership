import pyttsx3
import speech_recognition as sr
import webbrowser
import pywhatkit
import datetime
import random
import threading
import smtplib
from email.mime.text import MIMEText
import tkinter as tk
from tkinter import simpledialog
from assistant.voice import speak, listen  # Your original voice functions
import urllib.parse
import pyautogui
import time
import subprocess


# Voice Setup
engine = pyttsx3.init()
engine.setProperty('rate', 160)
engine.setProperty('volume', 0.9)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice

commands_log = []

jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "I told my computer a joke about UDP... but I'm not sure if it got it!",
    "Why did the programmer quit his job? Because he didn't get arrays!",
    "What do you call a fake noodle? An impasta!",
    "Why don't programmers like nature? It has too many bugs!",
    "How do you comfort a JavaScript bug? You console it!",
]

alarms = []

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn’t catch that.")
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""

def set_alarm(time_str, message="Alarm time!"):
    def alarm_trigger():
        speak(f"Alarm! {message}")
    alarm_time = datetime.datetime.strptime(time_str, "%H:%M")
    now = datetime.datetime.now()
    alarm_time = alarm_time.replace(year=now.year, month=now.month, day=now.day)
    if alarm_time < now:
        alarm_time += datetime.timedelta(days=1)
    delay = (alarm_time - now).total_seconds()
    threading.Timer(delay, alarm_trigger).start()
    speak(f"Alarm set for {time_str}")
    alarms.append((time_str, message))

def send_whatsapp():
    speak("Type the contact name. Make sure it's saved in your WhatsApp.")
    contact_name = input("👤 Contact Name: ")

    speak(f"Now speak the message to send to {contact_name}.")
    message = listen()
    print(f"📩 Message: {message}")

    speak(f"Sending your message to {contact_name} in 30 seconds via WhatsApp Web.")
    webbrowser.open("https://web.whatsapp.com")
    time.sleep(15)  # Let it load

    # Click search bar (adjust these coords if needed!)
    pyautogui.click(200, 200)
    time.sleep(2)
    pyautogui.write(contact_name)
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(2)

    pyautogui.write(message)
    pyautogui.press("enter")
    speak("Message sent successfully.")
    
def send_email():
    root = tk.Tk()
    root.withdraw()
    recipient = simpledialog.askstring("Recipient Email", "Enter recipient's email address:")

    if not recipient:
        speak("Email cancelled. No recipient provided.")
        return

    speak("What's the subject of the email?")
    subject = listen()

    speak("What should I say in the body?")
    body = listen()

    # URL encode all parts
    recipient_encoded = urllib.parse.quote(recipient)
    subject_encoded = urllib.parse.quote(subject)
    body_encoded = urllib.parse.quote(body)

    # Construct Gmail draft link
    mailto_link = f"https://mail.google.com/mail/?view=cm&fs=1&to={recipient_encoded}&su={subject_encoded}&body={body_encoded}"

    speak("Opening Gmail draft now. You can review and send the email yourself.")
    webbrowser.open(mailto_link)  


def process_command(command):
    commands_log.append(command)
    response = ""

    if "hello" in command or "hi" in command:
        response = "Hey there! JARVIS is ready to assist you."

    elif "time" in command:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        response = f"The current time is {now}."

    elif "date" in command:
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        response = f"Today is {today}."

    elif "set alarm" in command:
        import re
        match = re.search(r"(\d{1,2}):(\d{2})", command)
        if match:
            time_str = f"{int(match.group(1)):02d}:{match.group(2)}"
            set_alarm(time_str)
            return
        else:
            response = "Please say the time clearly like 'set alarm for 7:30'."

    elif "play song" in command or "play music" in command:
        speak("What song would you like me to play?")
        song = listen()
        pywhatkit.playonyt(song)
        response = f"Playing {song} on YouTube."

    elif "youtube" in command:
        webbrowser.open("https://youtube.com")
        response = "Opening YouTube."

    elif "gmail" in command:
        webbrowser.open("https://gmail.com")
        response = "Opening Gmail."

    elif "google" in command:
        webbrowser.open("https://google.com")
        response = "Opening Google."

    elif "instagram" in command:
        webbrowser.open("https://instagram.com")
        response = "Opening Instagram."

    elif "whatsapp" in command:
        webbrowser.open("https://web.whatsapp.com")
        response = "Opening WhatsApp Web."

    elif "spotify" in command:
        webbrowser.open("https://open.spotify.com")
        response = "Opening Spotify."

    elif "joke" in command:
        joke = random.choice(jokes)
        response = f"Here's a joke: {joke}"

    elif "features" in command or "what can you do" in command:
        response = ("I can tell jokes, set alarms, open websites like YouTube, Gmail, WhatsApp, "
                    "play music, tell the time and date, and much more!")

    elif "shutdown" in command or "bye" in command:
        response = "Shutting down. Call me anytime, buddy!"
        speak(response)
        exit()

    elif "send an email" in command:
        send_email()

    elif "send a message" in command:
        send_whatsapp()
    
    elif "thank" in command:
        response = "Always happy to help, Poori!"

    elif "how are you" in command:
        response = "I'm functioning at 100%. Hope you're doing great too!"

    else:
        response = "I didn't get that. Try saying 'help' to see what I can do."

    speak(response)

def jarvis_loop():
    speak("JARVIS online. How can I help you.")
    while True:
        command = listen()
        if command:
            process_command(command)

# Run it!
if __name__ ==
 "__main__":
    jarvis_loop()