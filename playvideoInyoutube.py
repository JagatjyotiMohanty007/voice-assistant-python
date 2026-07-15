import speech_recognition as sr
import pyttsx3 as pt
import pywhatkit as pk

print("All libraries imported successfully!")

listener = sr.Recognizer()
engine = pt.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()


def hear():
    command = ""

    try:
        with sr.Microphone() as mic:
            print("Listening...")
            voice = listener.listen(mic)
            command = listener.recognize_google(voice)
            command = command.lower()

            if "kodi" in command:
                command = command.replace("kodi", "")
                print(command)

    except Exception as e:
        print("Error:", e)

    return command


def run():
    command = hear()

    if "play" in command:
        song = command.replace("play", "").strip()
        speak("Playing " + song)
        pk.playonyt(song)


run()