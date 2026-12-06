# Friday: project notes

## Goal
Build a command-line assistant in Python and actually understand every line.
Rules: write it myself first, ask for hints before answers, explain code in my own words.

## Setup
- Windows, Git Bash, VS Code, Python venv (`source venv/Scripts/activate`)
- Copilot suggestions OFF while learning
- Scratch files and notes.txt are in .gitignore

## Project structure
- main.py: the input loop only (`from commands import actions`)
- commands.py: imports, command functions, the `actions` dictionary, the `allowed_apps` dictionary
- README.md, notes.md
- notes.txt: saved notes (ignored by git)

## Done
- Input loop with exit; empty input skipped with `if not parts: continue`
- Dictionary of commands, mapping names to (function, description) pairs
- Commands: hello, bye, time, joke, search, help, note, shownotes, open, apps, exit
- One-line arguments: `search how to make eggs` (.split(), " ".join(), parts[0], parts[1:])
- Safe search URLs with urllib.parse.quote_plus
- Guards at the top of commands that need input: message, then `return`
- Only the command is lowercased; args keep their capitals (open_app lowercases the app name itself)
- Split code into main.py and commands.py
- README written, GitHub repo created and pushed (branch renamed master -> main)
- `note`: appends a line to notes.txt in "a" mode
- `shownotes`: handles no file (os.path.exists), empty file (`if not content`), and prints each line (.splitlines())
- `open`: launches apps with subprocess.Popen using an allowed_apps dictionary (friendly name -> real program name)
- `apps`: lists allowed apps (show_allowed_apps is reused inside open_app)
- `help` shows a description for each command using .items() and unpacking
- `exit` is listed in `actions` as `(None, "closes the assistant")` just so help shows it; main.py handles it before the lookup

## In progress
- Commit and push step 4 (message: "Add note, shownotes, open, and help descriptions")
- Check `git status` first: notes.txt and venv should NOT show up

## Lessons learned
- `print = ...` overwrote print; calls need parentheses, not `=`
- Don't name things after built-ins (help, print, random.py, open)
- random.choice() needs a sequence (like a list)
- A function body runs when CALLED, not when defined (that's why show_help can use `actions` defined below it)
- Parameters are filled by position; defaults (args="") make them optional
- Missing-argument errors = called with fewer values than parameters
- parts[0] on an empty list gives IndexError
- Read the last line of a traceback first (NameError typo: qoute_plus)
- Empty string "" is not " "; use repr() to see what's really in a variable
- `if not x:` works for empty lists and strings; `return` exits a function early
- A guard must come BEFORE the work, or the work already happened (blank line written to the file)
- Programs shouldn't fail silently: tell the user what happened
- Each file only knows the names it imports itself; imports live where they're used
- `git reset HEAD~1` undoes a commit but keeps files; `git rm --cached` untracks a file
- "a" (append) creates the file if missing and keeps old content; "w" erases the file every time
- `with open(...) as f:` closes the file automatically when the block ends
- `\n` only works inside quotes; join strings with + or an f-string (`idea + "\n"`)
- Looping over a string gives one character at a time; .splitlines() turns it into a list of lines
- A file object is "used up" after .read(), so a later `for line in f` finds nothing
- .splitlines() is called on the whole string; .strip() is called on one line
- subprocess.run() waits for the program to close; Popen() doesn't, so the assistant keeps running
- The command goes in a list: `Popen(["notepad"])`, not one string with spaces
- Never pass raw user text to Popen: check it against allowed_apps first, then use the looked-up value
- Dictionary lookup is dictionary[key]: `allowed_apps[app]`, never `app[allowed_apps]`
- Guard 2 returns for unknown names, so `allowed_apps[app]` can never fail after it
- try/except FileNotFoundError keeps one bad command from crashing the whole loop
- Indentation decides what repeats: a `return` inside a `for` runs after the first item
- Unpacking: `action, description = actions[command]`. The left side gets assigned, so use NEW names (writing `actions, ... =` overwrote my dictionary)
- Store a function without parentheses (`say_hi`), call it with parentheses (`action(args)`)
- `for name, (func, desc) in actions.items()` unpacks key and pair in one line
- `_` is the convention for a value I'm ignoring

## Decisions
- LLM before voice: speech recognition is fuzzy, and exact-match commands handle fuzzy input badly. An LLM brain fixes that, and voice is a plug-in layer on top later.
- Hosted API first (best quality, teaches HTTP/JSON/keys/tool calling). Keep the model call in its own file (brain.py, one function like ask(text)) so a local model can be swapped in later.
- The model may only pick from my `actions` and `allowed_apps`. It never produces raw commands to run.
- API key goes in a `.env` file. Add `.env` to .gitignore BEFORE creating it, and check `git status` before every commit.

## Ideas for later
- Suggest a close match for unknown commands (the LLM may replace this)
- Note severity (`note high buy milk`): change the write AND read functions together
- `clearnotes` command (this would also create the empty-file case for real)
- Make `search`, `open_app`, `store_notes` parameters consistent with the others (args="") or keep them required on purpose
- Move the `-` formatting fully into show_help (descriptions stay plain text)
- Try a local model (e.g. Ollama) behind the same brain.py function

## Roadmap
1. Core loop and commands (done)
2. Arguments (done)
3. Organize and publish: commands.py, README, GitHub (done)
4. PC actions: open apps, subprocess, notes in a file, error handling (done, apart from commit/push and optional clearnotes)
5. LLM brain (NEXT): 
   a. .env + .gitignore for the API key
   b. send one message, print the reply (no commands yet)
   c. brain.py with ask(text)
   d. let the model choose from my actions (tool calling) and run them safely
   e. error handling: no internet, bad key, unknown request
6. Voice: text-to-speech, then speech input
7. Memory and config: JSON file, settings, logging
8. Polish: wake word, demo video, optional web dashboard

## Starting a new chat
Paste this file + current main.py and commands.py, then say which session I'm on.