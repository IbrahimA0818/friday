from datetime import datetime
import random
import webbrowser

def search():
    query = input("Search for: ")
    webbrowser.open(f"https://www.google.com/search?q={query}")

def show_time():
    now = datetime.now()
    print(now.strftime("%H:%M"))

def say_hi():
    print("Hi! there")

def say_bye():
    print("bye")

def tell_joke():
    jokes = [
        "what do u call a bear with no teeth?",
        "thing counters bp",
        "whose sus like didy",
    ]
    print(random.choice(jokes))


actions = {
    "hello" : say_hi,
    "bye" : say_bye,
    "time" : show_time,
    "joke" : tell_joke,
    "search" : search,
}

while True:
    word = input("say something: ").strip().lower()

    if word == "exit":
        break

    if word in actions:
        actions[word]()
    else:
        print("I don't understand that command.")

