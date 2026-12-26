from commands import actions
import brain
import router

last = None
while True:
    line = input("say something: ")

    if not line.strip():
        continue

    try:
        if line.strip().lower() in ("again", "do that again") and last:
            tool, args = last[1], last[2]   # reuse the last command
        else:
            tool, args = brain.route(line, last=last)
    except Exception as error:
        print(f"model unavailable ({error}), using keywords")
        tool, args = router.route(line)

    if tool == "exit":
        break

    if tool is None:
        print("i dont understand that command.")
        continue

    last = (line, tool, args)
    action, _ = actions[tool]
    action(args)