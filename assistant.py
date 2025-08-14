import speech_recognition as sr
import pyttsx3
import openai
import os

# ---------------- CONFIG ----------------
openai.api_key = ""  # Replace with your API key
# ----------------------------------------

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print(f"🤖 Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"✅ You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        print("❌ Didn't catch that.")
        return ""
    except sr.RequestError:
        print("❌ Could not connect to recognition service.")
        return ""

def ask_ai(prompt):
    """Send user input to OpenAI and get a response"""
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # You can use gpt-4 if available
            messages=[
                {"role": "system", "content": "You are a helpful voice assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    speak("AI Chat mode activated. Ask me anything!")
    while True:
        command = listen()
        if command:
            if "stop" in command or "exit" in command:
                speak("Goodbye!")
                break
            reply = ask_ai(command)
            speak(reply)
