from collections import Counter

def get_hint(secret: str, guess: str) -> str:
    bulls = sum(s == g for s, g in zip(secret, guess))
    shared = sum((Counter(secret) & Counter(guess)).values())   # matches, ignoring place
    return f"{bulls}A{shared - bulls}B"
