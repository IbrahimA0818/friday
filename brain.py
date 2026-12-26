import ollama

MODEL = "qwen3.5:9b"

SYSTEM = (
    "You route requests for a command-line assistant. "
    "Call a tool only if the user is clearly asking for that action right now. "
    "If no tool fits, the input is unclear, the user is only commenting or asking "
    "a general knowledge question, or the user says not to do something, call none. "
    "Questions about the user's own things, tasks or plans are answered from "
    "their saved notes, so call find for those."
)

# tool name: (description, name of its one argument, or None)
TOOLS = {
    "hello": ("Greet the user back", None),
    "bye": ("Say goodbye without closing", None),
    "time": ("Show the current time", None),
    "joke": ("Tell a joke", None),
    "search": ("Search Google", "query"),
    "help": ("List what the assistant can do", None),
    "note": ("Save a note", "text"),
    "shownotes": ("Show saved notes", None),
    "find": ("Look up the user's saved notes to answer what they need, have to do or planned", "question"),
    "open": ("Open an application on this PC", "app"),
    "apps": ("List which apps can be opened", None),
    "exit": ("Close the assistant", None),
    "none": ("Do nothing. Use this when no other tool was clearly requested", None),
}


def build_tool(name, description, arg):
    properties = {arg: {"type": "string"}} if arg else {}
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": properties,
                "required": list(properties),
            },
        },
    }


def route(line, model=MODEL, last=None):
    if not line.strip():
        return None, ""

    system = SYSTEM
    if last:
            system += (
        f" The previous request was {last[0]!r}, which ran the {last[1]} "
        f"tool with argument {last[2]!r}. If the new message asks to repeat "
        "it, call that same tool with that same argument. If the new message "
        "says 'too' or 'also' with a new thing, use the same tool on the new thing."
    )

    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": line},
        ],
        tools=[build_tool(name, *info) for name, info in TOOLS.items()],
        think=False,
        options={"temperature": 0},
    )

    calls = response.message.tool_calls
    if not calls:
        return None, ""

    name = calls[0].function.name
    if name == "none" or name not in TOOLS:
        return None, ""

    arg = TOOLS[name][1]
    value = calls[0].function.arguments.get(arg, "") if arg else ""
    return name, str(value).strip()