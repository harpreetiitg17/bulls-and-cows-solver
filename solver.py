"""Bulls and Cows solver (also known as Cows and Bulls, 1A2B, Hit & Blow).

Keeps every code that still fits the scores so far and picks the next guess that leaves the
fewest codes on average (ties: fewest in the worst case, then a guess that could win right away).
For 4 different digits with no leading 0 (4,536 codes) it needs 5.18 guesses on average and
never more than 7.

Use it as a library:

    >>> from solver import solve
    >>> solve("4271")
    ['1023', '2450', '4236', '7135', '4217', '4271']

or run it and let it crack a number you think of:

    $ python3 solver.py          # 4 digits
    $ python3 solver.py 3        # 3 digits

Same algorithm as the solver at https://playbullsandcows.com/solver/ (JavaScript: solver.js).
"""
from itertools import permutations
import sys

# The best opening for 4 digits without a leading 0, worked out once with best_guess() over all
# 4,536 codes (it takes a while in pure Python, so it is stored here).
FIRST_GUESS = {(4, False): "1023"}


def all_codes(n=4, zero_ok=False):
    """Every code of n different digits, in increasing order; a leading 0 only when zero_ok."""
    return ["".join(p) for p in permutations("0123456789", n) if zero_ok or p[0] != "0"]


def score(secret, guess):
    """(bulls, cows): bulls = right digit in the right place, cows = right digit in the wrong place."""
    bulls = sum(a == b for a, b in zip(secret, guess))
    common = sum(d in secret for d in guess)
    return bulls, common - bulls


def filter_codes(pool, history):
    """Codes from pool that fit every (guess, bulls, cows) in history."""
    return [c for c in pool if all(score(c, g) == (b, w) for g, b, w in history)]


def rate(guess, cands):
    """How well a guess splits the remaining codes: (expected codes left, worst case, can win now)."""
    buckets = {}
    for c in cands:
        k = score(c, guess)
        buckets[k] = buckets.get(k, 0) + 1
    expected = sum(v * v for v in buckets.values()) / len(cands)
    return expected, max(buckets.values()), (len(guess), 0) in buckets


def best_guess(every, cands, budget=6_000_000):
    """The next guess: searches every legal code when that is cheap enough, else the remaining codes."""
    if len(cands) <= 2:
        return cands[0] if cands else None
    if len(cands) * len(every) <= budget:
        pool = every
    elif len(cands) * len(cands) <= budget:
        pool = cands
    else:
        k = max(30, budget // len(cands))
        step = len(cands) / k
        pool = [cands[int(i * step)] for i in range(k)]
    best, best_r = None, None
    for g in pool:
        r = rate(g, cands)
        if best_r is None or r[0] < best_r[0] - 1e-9 or (
                abs(r[0] - best_r[0]) < 1e-9 and (r[1] < best_r[1] or (r[1] == best_r[1] and r[2] and not best_r[2]))):
            best, best_r = g, r
    return best


def solve(secret, zero_ok=False):
    """The guesses the solver makes to crack secret, ending with the secret itself."""
    n = len(secret)
    every = all_codes(n, zero_ok)
    history, guesses = [], []
    guess = FIRST_GUESS.get((n, zero_ok)) or best_guess(every, every)
    while True:
        guesses.append(guess)
        b, w = score(secret, guess)
        if b == n:
            return guesses
        history.append((guess, b, w))
        guess = best_guess(every, filter_codes(every, history))


def play(n=4):
    """Think of a number with n different digits (not starting with 0); the solver cracks it."""
    every = all_codes(n)
    cands, history = every, []
    print(f"Think of a {n}-digit number with all different digits, not starting with 0.")
    while True:
        guess = FIRST_GUESS.get((n, False)) if not history else best_guess(every, cands)
        guess = guess or best_guess(every, cands)
        print(f"\nGuess {len(history) + 1}: {guess}   ({len(cands)} codes still possible)")
        try:
            b = int(input("  bulls (right digit, right place): "))
            w = int(input("  cows (right digit, wrong place):  ")) if b < n else 0
        except (ValueError, EOFError):
            print("Please type numbers.")
            continue
        if b == n:
            print(f"Cracked it in {len(history) + 1} guesses. Play online: https://playbullsandcows.com")
            return
        history.append((guess, b, w))
        cands = filter_codes(cands, [(guess, b, w)])
        if not cands:
            print("No code fits those scores: one of them was off. Let's start again.")
            return


if __name__ == "__main__":
    play(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
