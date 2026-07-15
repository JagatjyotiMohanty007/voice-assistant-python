import speech_recognition as sr
import pyttsx3
import pywhatkit


# ----------------------------------
# Initialize recognizer and engine
# ----------------------------------
listener = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    """
    Convert text to speech.
    """
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def hear():
    """
    Listen for voice commands.
    """

    command = ""

    try:
        with sr.Microphone() as source:

            print("Listening...")

            listener.adjust_for_ambient_noise(source)

            audio = listener.listen(source)

            command = listener.recognize_google(audio)

            command = command.lower()


            print("You:", command)

    except sr.UnknownValueError:
        print("Could not understand audio.")

    except sr.RequestError:
        print("Speech Recognition service unavailable.")

    except Exception as e:
        print("Error:", e)

    return command


def run_assistant():
    """
    Execute supported commands.
    """

    command = hear()

    if not command:
        return

    if command.startswith("play"):

        song = command.replace("play", "").strip()

        if song:
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)

    else:
        speak("Sorry, I don't know that command yet.")


if __name__ == "__main__":

    print("=" * 50)
    print("Simple Voice Assistant")
    print("=" * 50)

    run_assistant()