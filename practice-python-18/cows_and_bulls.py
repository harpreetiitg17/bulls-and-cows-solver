import random
from collections import Counter

def cows_and_bulls(secret, guess):
    # Practice Python's names: a cow is a right digit in the right place,
    # a bull is a right digit in the wrong place (the usual game swaps them)
    cows = sum(s == g for s, g in zip(secret, guess))
    shared = sum((Counter(secret) & Counter(guess)).values())  # matches, ignoring place
    return cows, shared - cows

def plural(n, word):
    return f"{n} {word}" if n == 1 else f"{n} {word}s"

def main():
    secret = str(random.randint(1000, 9999))   # digits may repeat, e.g. 1123
    print("Welcome to the Cows and Bulls Game!")
    print("Enter a number:")
    guesses = 0
    while True:
        guess = input(">>> ").strip()
        if len(guess) != 4 or any(c not in "0123456789" for c in guess):
            print("Type a 4-digit number.")
            continue
        guesses += 1
        cows, bulls = cows_and_bulls(secret, guess)
        if cows == 4:
            print(f"You got it in {guesses} guesses!" if guesses > 1 else "First try!")
            return guesses
        print(f"{plural(cows, 'cow')}, {plural(bulls, 'bull')}")

if __name__ == "__main__":
    main()
