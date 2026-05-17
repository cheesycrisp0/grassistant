import os
import webbrowser
from datetime import datetime

def open_itunes():
    os.system("start itunes")

def open_zen():
    os.system("start zen")

def tell_time():
    now = datetime.now().strftime("%I:%M %p")
    return f"The time is {now}"

def search_youtube(query):
    url = f"https://www.youtube.com/results?search_query={query}"
    webbrowser.open(url)

def search_google(query):
    url = f"https://www.google.com/search?client=firefox-b-d&q={query}"
    webbrowser.open(url)