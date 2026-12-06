from commands import actions

while True:
    line = input("say something: ").strip( )
    parts = line.split()

    if not parts:
        continue


    command = parts[0].lower()
    args = " ".join(parts[1:])

    if command == "exit": 
        break

    if command in actions:
        action, description = actions[command]
        action(args)
    else:
        print("i dont understand that command.")