from commands import actions
import brain
import router

while True:
    line = input("say something: ")

    if not line.strip():
        continue

    try:
        tool, args = brain.route(line)
    except Exception as error:
        print(f"model unavailable ({error}), using keywords")
        tool, args = router.route(line)

    if tool == "exit":
        break

    if tool is None:
        print("i dont understand that command.")
        continue

    action, _ = actions[tool]
    action(args)