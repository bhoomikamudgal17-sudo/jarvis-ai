import streamlit as st
import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
import datetime
import webbrowser

st.set_page_config(page_title="Jarvis AI", page_icon="🤖")

st.title("🎙️ Jarvis Voice Assistant")
st.write("Talk to Jarvis — your personal AI assistant.")

def say(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.write("🎧 Listening...")
        r.pause_threshold = 1
        audio = r.listen(source, timeout=5, phrase_time_limit=5)
    try:
        query = r.recognize_google(audio, language='en-in')
        return query
    except:
        return "Sorry, I could not understand."

if st.button("🎤 Start Listening"):
    query = takeCommand()
    st.write(f"**You said:** {query}")

    if "play" in query:
        song = query.replace("play", "").strip()
        say(f"Playing {song}")
        pywhatkit.playonyt(song)

    elif "time" in query:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        say(f"The time is {current_time}")
        st.write(f"The time is {current_time}")

    elif "wikipedia" in query or "search about" in query:
        say("Searching Wikipedia...")
        topic = query.replace("wikipedia", "").replace("search", "").replace("about", "").strip()
        try:
            results = wikipedia.summary(topic, sentences=2)
            say(f"According to Wikipedia, {results}")
            st.write(results)
        except:
            say("Sorry, I couldn’t find anything.")

    elif "open youtube" in query:
        say("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "stop" in query or "exit" in query:
        say("Goodbye Bhoomika!")
