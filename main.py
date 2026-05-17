import pyttsx3
from commands import handle_command
from speech import listen 

engine = pyttsx3.init()

print("Assistant started")

while True:
    command = listen()
    
    if command.lower() == "exit":
        break

    response = handle_command(command)

    print("Assistant:", response)

    engine.say(response)
    engine.runAndWait()