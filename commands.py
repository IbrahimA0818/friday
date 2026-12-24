from datetime import datetime
import os
import random
import webbrowser
from urllib.parse import quote_plus
import subprocess

def show_allowed_apps(arg=""):
    for name in allowed_apps:
        print("-", name)
def open_app(app):
    if not app:
        print("What app do you want to open up? Try: open notepad")
        return
    app = app.lower()
    if app not in allowed_apps:
        print(f"{app} not found, allowed apps:")
        show_allowed_apps()
        return
    try:
        real_app = allowed_apps[app]
        subprocess.Popen([real_app])
        print("done")
    except FileNotFoundError:
        print(f"I couldn't find {app} \n")




def show_notes(arg=""):
    if os.path.exists("notes.txt"):
        with open("notes.txt", "r") as f:
            content = f.read()
        if not content:
            print("The file is empty")
        else:
            for line in content.splitlines():
                print(line)

    else:
        print("No notes exist yet. Try: note bake a cake.")

def store_notes(idea):
    if not idea:
        print("what do you want to note? Try: note tidy up")
        return

    with open("notes.txt", "a") as f:
        f.write(idea + "\n")
    print("note added.")

def search(query):
    if not query:
        print("What are you searching for? Try: search how to make eggs")
        return

    safe = quote_plus(query)
    webbrowser.open(f"https://www.google.com/search?q={safe}")

def show_time(args=""):
    now = datetime.now()
    print(now.strftime("%H:%M"))

def say_hi(args=""):
    print("Hi! there")

def say_bye(args=""):
    print("bye")

def tell_joke(args=""):
    jokes = [
        "what do u call a bear with no teeth?.... gummy bears!!!!",
        "thing counters bp..... ;]",
        "whose sus like imposter  0_0",
    ]
    print(random.choice(jokes))

def show_help(args=""):
    print("Available commands: ")
    for word, (_, description) in actions.items():
        print("-", word, "-", description)



actions = {
    "hello" : (say_hi, "says hi"),
    "bye" : (say_bye, "says bye"),
    "time" : (show_time, "shows the current time"),
    "joke" : (tell_joke, "tells a joke"),
    "search" : (search, "searches Google"),
    "help" : (show_help, "shows available commands"),
    "note" : (store_notes, "adds a note"),
    "shownotes"  : (show_notes, "shows saved notes"),
    "open": (open_app, "opens an allowed app"),
    "apps" : (show_allowed_apps, "shows allowed apps"),
    "exit": (None, "closes the assistant"), # handled in main.py never called
}

allowed_apps = {
    "notepad" : "notepad",
    "calculator" : "calc",
}
