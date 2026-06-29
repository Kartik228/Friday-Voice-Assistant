import speech_recognition as sr
import pyttsx3
import webbrowser
import requests
import datetime
import os
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
WEATHER_API_KEY=os.getenv("WEATHER_API_KEY")

client=OpenAI(api_key=OPENAI_API_KEY)
engine=pyttsx3.init()
engine.setProperty("rate",170)
r=sr.Recognizer()

def speak(text):
    print("Friday:",text)
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source,0.5)
        print("Listening...")
        audio=r.listen(source)
    try:
        text=r.recognize_google(audio).lower()
        print("You:",text)
        return text
    except:
        return ""

def ask_ai(prompt):
    response=client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role":"system","content":"You are Friday. Reply briefly."},
            {"role":"user","content":prompt}
        ]
    )
    return response.choices[0].message.content

def weather(city):
    url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    data=requests.get(url).json()
    if data["cod"]!=200:
        speak("City not found")
        return
    temp=data["main"]["temp"]
    desc=data["weather"][0]["description"]
    speak(f"{city} is {temp} degrees with {desc}")

def process(command):
    if "open google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google")

    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif "open github" in command:
        webbrowser.open("https://github.com")
        speak("Opening GitHub")

    elif "time" in command:
        speak(datetime.datetime.now().strftime("%I:%M %p"))

    elif "date" in command:
        speak(datetime.datetime.now().strftime("%d %B %Y"))

    elif "weather" in command:
        speak("City?")
        city=listen()
        if city:
            weather(city)
    elif "open chrome" in command:
        os.startfile(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

    elif "open notepad" in command:
        os.system("notepad")

    elif "open calculator" in command:
        os.system("calc")

    elif "search" in command:
        query=command.replace("search","").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        speak(f"Searching {query}")

    elif "play" in command:
        song=command.replace("play","").strip()
        webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
        speak(f"Playing {song}")

    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        exit()

    else:
        try:
            answer=ask_ai(command)
            speak(answer)
        except:
            speak("I couldn't connect to OpenAI.")

def greet():
    hour=datetime.datetime.now().hour
    if hour<12:
        speak("Good morning")
    elif hour<18:
        speak("Good afternoon")
    else:
        speak("Good evening")
    speak("Friday is online")

def run():
    greet()
    while True:
        command=listen()
        if command=="":
            continue
        if "friday" in command:
            command=command.replace("friday","").strip()
        if command:
            process(command)
if __name__=="__main__":
    run()