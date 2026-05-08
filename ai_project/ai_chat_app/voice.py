import speech_recognition as sr
from plyer import audio

def record_and_recognize():
    r = sr.Recognizer()
    # For desktop testing; on mobile, use plyer for mic access
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio_data = r.listen(source)
            text = r.recognize_google(audio_data)
            return text
    except sr.UnknownValueError:
        return "Could not understand audio"
    except sr.RequestError:
        return "Speech service error"