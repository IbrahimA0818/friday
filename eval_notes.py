import json
import sys

from search import meaning_search, pick_note, top3_then_pick, word_search

MODES = {
    "words": word_search,
    "meaning": meaning_search,
    "pick": top3_then_pick,   # embeddings choose 3, qwen picks 1
    "all": pick_note,         # qwen reads every note
}

mode = sys.argv[1] if len(sys.argv) > 1 else "words"
find = MODES[mode]

with open("notes_eval.json") as f:
    data = json.load(f)

top1 = top3 = 0

for case in data["questions"]:
    results = find(case["question"], data["notes"])
    good = case["expected"]

    if results and results[0] in good:
        top1 += 1
    else:
        print(f"WRONG FIRST: {case['question']!r} got {results}")

    if any(note in good for note in results):
        top3 += 1

total = len(data["questions"])
summary = f"{mode}: top-1 {top1}/{total}"

# the pick modes only return one note, so top-3 means nothing for them
if mode in ("words", "meaning"):
    summary += f", top-3 {top3}/{total}"

print(summary)