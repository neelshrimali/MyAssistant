from speech_to_text import listen
from llm import ask_ai
from tts import speak

while True:

    user_input = listen()

    print("You:", user_input)
    reply = ask_ai(user_input)
    print("Nova:", reply)
    speak(reply)
    