import speech_recognition as sr
import pyttsx3
import requests

# Voice Engine
engine = pyttsx3.init("sapi5")
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

def speak(text):
    print("Lumin:", text)
    engine.say(text)
    engine.runAndWait()

# Voice Input
def take_command():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        query = recognizer.recognize_google(audio)
        print("You:", query)
        return query

    except:
        return ""

# AI Response (Ollama)
def ask_ai(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "deepseek-r1",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        return response.json()["response"]

    except Exception as e:
        return "Sorry, I cannot connect to my AI model."

# Main Program
speak("Hello! I am Lumin. How can I help you?")

while True:
    query = take_command()

    if query:
        if query.lower() in ["exit", "quit", "stop"]:
            speak("Goodbye!")
            break

        answer = ask_ai(query)
        speak(answer)