import speech_recognition as sr

def live_speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something...")
        audio = recognizer.listen(source)
    try:
        print("You said: " + recognizer.recognize_google(audio))
    except Exception as e:
        print("Error: Could not process audio.")

live_speech_to_text()