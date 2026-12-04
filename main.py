from datetime import datetime

def show_time():
    now = datetime.now()
    print(now.strftime("%H:%M"))

def say_hi():
    print("Hi! there")

def say_bye():
    print("bye")


actions = {
    "hello" : say_hi,
    "bye" : say_bye,
    "time" : show_time
}
user_input = "hello"
actions[user_input]()

while True:
    word = input("say something: ").strip().lower()

    if word == "exit":
        break

    if word in actions:
        actions[word]()
    else:
        print("I don't understand that command.")


# while True: 
#     answer = input("> ")
#     if answer == "stop":
#         break
#     print("you said: ", answer)