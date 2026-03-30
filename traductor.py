# Voice translator

import speech_recognition as sr
from gtts import gTTS
from translate import Translator
import pygame
import os
import time
from langdetect import detect

# Function to speak text
def speak(text, lang="en", slow=False):
    tts = gTTS(text=text, lang=lang, slow=slow)
    filename = "output.mp3"
    tts.save(filename)

    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        continue

    pygame.mixer.quit()
    os.remove(filename)

#listen from microphone

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... speak now!")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print(f"You said {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I couldn't understand the audio")
        return None
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return None
    
#Main loop
print("voice translator is ready")

while True:
    spoken_text = listen()
    if not spoken_text:
        continue

    detected_lang = detect(spoken_text)
    print(f"Detected language: {detected_lang}")

    target_lang = "en" if detected_lang.startswith("es") else "es"

    translator = Translator(from_lang=detected_lang, to_lang=target_lang)
    translation = translator.translate(spoken_text)
    print(f"Translation ({target_lang}): {translation}")

    
    
    speak(translation, lang=target_lang, slow=False)
    time.sleep(1)