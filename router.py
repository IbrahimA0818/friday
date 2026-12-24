from commands import actions

def route(line):
    parts = line.split()

    if not parts:
        return None, ""

    command = parts[0].lower()
    args = " ".join(parts[1:])

    if command not in actions:
        return None, ""

    return command, args