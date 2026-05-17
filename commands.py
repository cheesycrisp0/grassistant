from actions import *

# def open_app(command):
#     words = command.split()
#     if words[0].lower() == "open":
#         app_name = " ".join(words[1:])
#         os.system(f"start {app_name}")
#         return f"Opening {app_name}"

def handle_command(command):
    command = command.lower()

    if "open itunes" in command:
        open_itunes()
        return "Opening Itunes"

    elif "open zen" in command:
        open_zen()
        return "Opening Zen"

    elif "time" in command:
        return tell_time

    elif "youtube" in command:
        query = command.replace("youtube", "")
        search_youtube(query)
        return f"Searching YouTube for {query}"
    
    elif "google" in command:
        query = command.replace("google", "")
        search_google(query)
        return f"Searching Google for {query}"


    return "I don't understand that command"