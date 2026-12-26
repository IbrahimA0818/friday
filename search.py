import math

import ollama

MODEL = "nomic-embed-text"


def embed(texts):
    """Turn each text into a list of numbers that captures its meaning."""
    return ollama.embed(model=MODEL, input=texts).embeddings


def similarity(a, b):
    """Cosine similarity: higher means closer in meaning."""
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))


def meaning_search(question, notes, k=3):
    vectors = embed(["search_document: " + note for note in notes])
    query = embed(["search_query: " + question])[0]
    scores = [similarity(query, vector) for vector in vectors]
    ranked = sorted(zip(scores, notes), reverse=True)
    return [note for _, note in ranked[:k]]


def word_search(question, notes, k=3):
    """Baseline: rank notes by how many words they share with the question."""
    words = set(question.lower().split())
    scored = [(len(words & set(note.lower().split())), note) for note in notes]
    ranked = sorted(scored, key=lambda pair: pair[0], reverse=True)
    return [note for score, note in ranked[:k] if score > 0]


def pick_note(question, candidates):
    """Ask the chat model which candidate answers the question, if any."""
    numbered = "\n".join(f"{i}. {note}" for i, note in enumerate(candidates, 1))
    response = ollama.chat(
        model="qwen3.5:9b",
        messages=[{
            "role": "user",
            "content": (
                f"Notes:\n{numbered}\n\nQuestion: {question}\n"
                "Reply with only the number of the note that best answers it, "
                "or 0 if none do."
            ),
        }],
        think=False,
        options={"temperature": 0},
    )
    reply = response.message.content.strip().rstrip(".")
    if reply.isdigit() and 1 <= int(reply) <= len(candidates):
        return [candidates[int(reply) - 1]]
    return []


def top3_then_pick(question, notes):
    return pick_note(question, meaning_search(question, notes))