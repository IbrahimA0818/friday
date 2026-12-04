# Friday: project notes

## Goal
Build a command-line assistant in Python and actually understand every line.
Rules: write it myself first, ask for hints before answers, explain code in my own words.

## Setup
- Windows, Git Bash, VS Code, Python venv (`source venv/Scripts/activate`)
- Copilot suggestions OFF while learning
- Scratch files are in .gitignore

## Project structure
- main.py: the input loop only (`from commands import actions`)
- commands.py: imports, command functions, the `actions` dictionary
- README.md, notes.md

## Done
- Input loop with exit; empty input skipped with `if not parts: continue`
- Dictionary of commands mapping names to functions
- Commands: hello, bye, time, joke, search, help
- One-line arguments: `search how to make eggs` (.split(), " ".join(), parts[0], parts[1:])
- Safe search URLs with urllib.parse.quote_plus
- `search` with no text prints a message and returns early
- Only the command is lowercased; args keep their capitals
- Split code into main.py and commands.py

## In progress
- Write README in my own words
- Create GitHub repo and push (branch renamed master -> main)

## Lessons learned
- `print = ...` overwrote print; calls need parentheses, not `=`
- Don't name things after built-ins (help, print, random.py)
- random.choice() needs a sequence (like a list)
- A function body runs when CALLED, not when defined
- Parameters are filled by position; defaults (args="") make them optional
- Missing-argument errors = called with fewer values than parameters
- parts[0] on an empty list gives IndexError
- Read the last line of a traceback first (NameError typo: qoute_plus)
- Use variables in the call: actions[command](args)
- Empty string "" is not " "; use repr() to see what's really in a variable
- `if not x:` works for empty lists and strings; `return` exits a function early
- Programs shouldn't fail silently: tell the user what happened
- Each file only knows the names it imports itself; imports live where they're used
- `git reset HEAD~1` undoes a commit but keeps files; `git rm --cached` untracks a file

## Ideas for later
- help could show a short description for each command
- Suggest a close match for unknown commands

## Roadmap
1. Core loop and commands (done)
2. Arguments (done)
3. Organize and publish: commands.py (done), README, GitHub (in progress)
4. PC actions: open apps, subprocess, save/read notes in a file, error handling
5. Voice: text-to-speech, then speech input
6. LLM brain: API or local model, natural language instead of exact commands
7. Memory and config: JSON file, settings, logging
8. Polish: wake word, demo video, optional web dashboard

## Starting a new chat
Paste this file + current main.py and commands.py, then say which session I'm on.