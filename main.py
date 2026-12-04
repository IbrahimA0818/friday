def say_hi():
    print("Hi! there")

def say_bye():
    print("bye")


actions = {
    "hello" : say_hi,
    "bye" : say_bye,
}
user_input = "hello"
actions[user_input]()