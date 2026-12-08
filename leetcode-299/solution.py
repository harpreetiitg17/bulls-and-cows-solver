class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = cows = 0
        balance = [0] * 10      # > 0: unmatched copies in secret; < 0: in guess
        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
                continue
            s, g = int(s), int(g)
            if balance[s] < 0:  # the guess already had an unmatched s
                cows += 1
            if balance[g] > 0:  # the secret already had an unmatched g
                cows += 1
            balance[s] += 1
            balance[g] -= 1
        return f"{bulls}A{cows}B"
