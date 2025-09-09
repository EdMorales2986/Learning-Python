# Today's goal: Voice assistant

# pyttsx3 is a text-to-speech conversion library in Python.
# It works offline and is compatible with both Python 2 and 3.
# speech_recognition is a library that helps in performing speech recognition, with support for several engines and APIs, online and offline.
# webbrowser is a standard library module that provides a high-level interface to allow displaying Web-based documents to users.
# pywhatkit is a Python library with various features, including sending WhatsApp messages, playing YouTube videos, and more.
# yfinance is a library that provides a way to access financial data from Yahoo Finance.
# wikipedia is a library that makes it easy to access and parse data from Wikipedia.
# pyjokes is a library for programming and developer jokes.

import pyttsx3
import speech_recognition as sr
import pywhatkit
import yfinance as yf
import pyjokes
import webbrowser
import wikipedia
import datetime

# Listening function to capture voice input
def audio_to_text():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        # query = r.recognize_google(audio, language='es-ar')
        print(f"User said: {query}")
    except Exception as e:
        print("Say that again please...")
        return "None"
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        return "None"
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return "None"
    return query.lower()

def text_to_speech(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    # for voice in voices:
    #     print(f"Voice: {voice.name}, ID: {voice.id}")
    engine.setProperty('voice', voices[1].id)  # Change index for different voices. [0] for spanish, [1] for english
    engine.say(text)
    engine.runAndWait()

def live_tts():
    while True:
        text = audio_to_text()
        if text == "none":
            continue
        elif "stop" in text or "exit" in text or "quit" in text:
            # text_to_speech("Exiting. Goodbye!")
            text_to_speech("Saliendo. ¡Adiós!")
            break
        else:
            text_to_speech(text)

def day_of_week():
    # day = datetime.datetime.now().strftime("%A")
    # text_to_speech(f"Today is {day}")
    today = datetime.date.today()
    weekday = today.weekday()
    days_spanish = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    days_english = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    text_to_speech(f"Today is {days_english[weekday]}")   
    # text_to_speech(f"Hoy es {days_spanish[weekday]}")

def tell_time():
    # now = datetime.datetime.now().strftime("%H:%M") # 24-hour format
    now = datetime.datetime.now().strftime("%I:%M %p") # 12-hour format
    text_to_speech(f"The time is {now}")
    # text_to_speech(f"La hora es {now}")

def salute():
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        text_to_speech("Good morning!")
        # text_to_speech("¡Buenos días!")
    elif 12 <= hour < 18:
        text_to_speech("Good afternoon!")
        # text_to_speech("¡Buenas tardes!")
    else:
        text_to_speech("Good evening!")
        # text_to_speech("¡Buenas noches!")
    text_to_speech("I am your voice assistant. How can I help you?")
    # text_to_speech("Soy tu asistente personal. ¿Cómo puedo ayudarte?")

def voice_assistant():
    salute()
    while True:
        text = audio_to_text()
        if text == "none":
            continue
        elif "stop" in text or "exit" in text or "quit" in text:
            text_to_speech("Exiting. Goodbye!")
            # text_to_speech("Saliendo. ¡Adiós!")
            break
        elif "play" in text:
            song = text.replace("play", "").strip()
            text_to_speech(f"Playing {song}")
            pywhatkit.playonyt(song)
        elif "time" in text:
            tell_time()
        elif "day" in text:
            day_of_week()
        elif "who is" in text or "what is" in text or "tell me about" in text:
            person = text.replace("who is", "").replace("what is", "").replace("tell me about", "").strip()
            wikipedia.set_lang("en")  # Change to "es" for Spanish
            info = wikipedia.summary(person, sentences=2)
            print(info)
            text_to_speech(info)
        elif "joke" in text:
            joke = pyjokes.get_joke()
            print(joke)
            text_to_speech(joke)
        elif "open youtube" in text:
            webbrowser.open("https://www.youtube.com")
            text_to_speech("Opening YouTube")
        elif "open google" in text:
            webbrowser.open("https://www.google.com")
            text_to_speech("Opening Google")
        elif "search for" in text:
            query = text.replace("search for", "").strip()
            pywhatkit.search(query)
            text_to_speech(f"Searching for {query}")
        elif "stock price of" in text:
            company = text.replace("stock price of", "").strip()
            ticker = yf.Ticker(company)
            try:
                price = ticker.info['regularMarketPrice']
                text_to_speech(f"The current stock price of {company} is {price} dollars")
            except KeyError:
                text_to_speech(f"Sorry, I could not find the stock price for {company}")
        elif "thank you" in text or "thanks" in text:
            text_to_speech("You're welcome!")
        else:
            text_to_speech("I did not understand that. Please try again.")

# input = audio_to_text()
# text_to_speech(input)
# live_tts()
# day_of_week()
# tell_time()\
voice_assistant()
