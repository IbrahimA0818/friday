# Friday

A command-line assistant in Python that runs a local LLM on your own PC. The model decides which command you meant; my code decides whether and how to run it.

## What it does

| Command | Action |
|---|---|
| `hello`, `bye`, `joke` | Small talk |
| `time` | Show the current time |
| `search` | Open a Google search |
| `note`, `shownotes` | Save and read notes |
| `find` | Ask a question about your notes |
| `open`, `apps` | Open an allowed app, or list them |
| `help`, `exit` | List commands, or quit |

You can also ask in plain language, such as "can u open calculator".

## How it works

1. `brain.py` sends your text and a list of tools to `qwen3.5:9b` through Ollama.
2. The model picks a tool, or `none`. It runs nothing itself.
3. `main.py` runs the matching function from `commands.py`.
4. Apps open only if they are in `allowed_apps`.

If Ollama is unavailable, Friday falls back to keyword matching (`router.py`).

## Setup

Requires Windows, Python and [Ollama](https://ollama.com).

```bash
git clone https://github.com/IbrahimA0818/friday.git
cd friday
python -m venv venv
source venv/Scripts/activate   # Git Bash
pip install -r requirements.txt
ollama pull qwen3.5:9b
ollama pull nomic-embed-text
python main.py
```

## Evaluation

`router_eval.json` holds 43 phrases, each with the expected tool and argument. A case passes only if both match exactly.

| Router | Total | Requests needing a tool | Should do nothing |
|---|---|---|---|
| qwen3.5:9b | 36/43 | 30/34 | 6/9 |

The keyword baseline scored 21/41 (12/32 and 9/9) before the two `find` cases were added.

```bash
python eval_router.py              # keywords
python eval_router.py qwen3.5:9b   # model
```

### What I changed

On the first 40 cases, the model scored 32 and often chose a tool when it should have done nothing. Adding an explicit `none` tool and clearer instructions raised it to 34.

### Where it still fails

- **Acts when it shouldn't:** "what time should i go to bed" shows the time, "that joke was terrible" tells a joke, and "i had a great time yesterday" says hello.
- **Rewords arguments:** "the weather in Kent" becomes "weather in Kent", and "i need to buy milk" becomes "buy milk". The tool is right.
- **Very short typos:** "tim" is read as a greeting.

The prompt was tuned while looking at these cases, so the score is likely optimistic for new phrasing.

## Note search

`notes_eval.json` holds 20 test notes and 16 questions, all of which have an answer.

| Method | Right note first |
|---|---|
| Matching words | 2/16 |
| Embeddings (`nomic-embed-text`) | 11/16 (15/16 in the top 3) |
| Embeddings pick 3, model picks 1 | 13/16 |
| Model reads every note (used by `find`) | 16/16 |

Reading every note will not scale to a long list; the embedding step is there for that.

It first failed inside Friday, because the router treated note questions as general questions and never called `find`. Fixing the router's instructions solved it, so the parts need testing together too.

```bash
python eval_notes.py words    # or meaning, pick, all
```

## Next

- Conversation memory for follow-ups
- Test questions that no note answers
- Compare smaller and larger models
- Add unseen test phrases