from commands import actions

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