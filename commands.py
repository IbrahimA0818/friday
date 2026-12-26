from datetime import datetime
import os
import random
import webbrowser
from urllib.parse import quote_plus
import subprocess
from search import pick_note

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

def find_note(args=""):
    if not args:
        print("what should i look for?")
        return
    if not os.path.exists("notes.txt"):
        print("you have no notes yet.")
        return
    with open("notes.txt") as f:
        notes = [line for line in f.read().splitlines() if line.strip()]
    if not notes:
        print("you have no notes yet.")
        return
    try:
        results = pick_note(args, notes)
    except Exception as error:
        print(f"model unavailable ({error})")
        return
    print(results[0] if results else "no matching note.")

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
    "find" : (find_note, "searches your notes"),
    "open": (open_app, "opens an allowed app"),
    "apps" : (show_allowed_apps, "shows allowed apps"),
    "exit": (None, "closes the assistant"), # handled in main.py never called
}

allowed_apps = {
    "notepad" : "notepad",
    "calculator" : "calc",
    "calc" : "calc",
}