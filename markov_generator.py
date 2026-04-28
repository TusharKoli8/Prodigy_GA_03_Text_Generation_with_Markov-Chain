import random

def build_chain(text, n=2):
    chain = {}
    for i in range(len(text) - n):
        state = text[i:i+n]
        next_char = text[i+n]
        if state not in chain:
            chain[state] = {}
        chain[state][next_char] = chain[state].get(next_char, 0) + 1
    return chain

def generate_text(chain, length=300):
    if not chain:
        return "No training data."
    start_state = random.choice(list(chain.keys()))
    result = start_state
    state = start_state
    while len(result) < length:
        if state not in chain or not chain[state]:
            break
        next_chars = list(chain[state].keys())
        weights = [chain[state][c] for c in next_chars]
        next_char = random.choices(next_chars, weights=weights)[0]
        result += next_char
        state = state[1:] + next_char
    return result

# Training text (expand with your own corpus)
text = """
It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness, it was the epoch of belief, it was the epoch of incredulity, it was the season of Light, it was the season of Darkness, it was the spring of hope, it was the winter of despair. We had everything before us, we had nothing before us, we were all going direct to Heaven, we were all going direct the other way.
"""  # From A Tale of Two Cities (public domain)

chain = build_chain(text)
print(generate_text(chain))