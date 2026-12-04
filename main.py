from datetime import datetime
import random
import webbrowser
from urllib.parse import quote_plus

def search(query):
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
        "what do u call a bear with no teeth?",
        "thing counters bp",
        "whose sus like didy",
    ]
    print(random.choice(jokes))

def show_help(args=""):
    print("Available commands: ")
    for word in actions:
        print("-", word)



actions = {
    "hello" : say_hi,
    "bye" : say_bye,
    "time" : show_time,
    "joke" : tell_joke,
    "search" : search,
    "help" : show_help,
}

while True:
    line = input("say something: ").strip( ).lower()
    parts = line.split()

    if not parts:
        continue


    command = parts[0]
    args = " ".join(parts[1:])

    if command == "exit": 
        break

    if command in actions:
        actions[command](args)
    else:
        print("i dont understand that command.")