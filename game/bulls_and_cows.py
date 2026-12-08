import random

def make_secret(n=4):
    first = random.choice("123456789")                 # can't start with 0
    rest = random.sample([d for d in "0123456789" if d != first], n - 1)
    return first + "".join(rest)

def score(secret, guess):
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = len(set(secret) & set(guess)) - bulls       # digits never repeat here
    return bulls, cows

def play(n=4):
    secret = make_secret(n)
    print(f"I'm thinking of a {n}-digit number. All its digits are different.")
    guesses = 0
    while True:
        guess = input("Your guess: ").strip()
        if len(guess) != n or not set(guess) <= set("0123456789") or len(set(guess)) != n:
            print(f"Type {n} different digits.")
            continue
        guesses += 1
        bulls, cows = score(secret, guess)
        if bulls == n:
            print(f"You cracked it in {guesses} guesses!" if guesses > 1 else "First try!")
            return guesses
        print(f"Bulls: {bulls}  Cows: {cows}")

if __name__ == "__main__":
    play()
