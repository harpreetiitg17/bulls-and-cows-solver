# Bulls and Cows solver and game (Python + JavaScript)

**Bulls and Cows** (also called **Cows and Bulls**, **1A2B**, **Hit & Blow**, **Pico Fermi Bagels** or
숫자야구) is the classic code-breaking game: one player picks a secret number with all different
digits, the other guesses, and every guess is scored:

- **Bull**: a right digit in the right place
- **Cow**: a right digit in the wrong place

Secret `4271`, guess `1234` → **1 bull** (the 2) and **2 cows** (the 1 and the 4).

This repo has a solver that cracks any 4-digit code in **5.18 guesses on average, never more than 7**,
a 30-line playable game in Python and in Node.js, and LeetCode 299 ("Bulls and Cows") solutions.

▶ **Play it online with a friend, against the computer, or the daily code: [playbullsandcows.com](https://playbullsandcows.com/?utm_source=github)**
· [Online solver](https://playbullsandcows.com/solver/?utm_source=github)
· [Rules and strategy](https://playbullsandcows.com/how-to-play/?utm_source=github)

## The solver

It keeps every code that still fits the scores so far and picks the guess that leaves the fewest codes
on average (ties: fewest in the worst case, then a guess that could win right away).

| Game | Codes | Average guesses | Most guesses |
|---|---|---|---|
| 4 different digits, no leading 0 | 4,536 | 5.18 | 7 |
| 3 different digits, no leading 0 | 648 | 4.93 | 7 |
| 1A2B (4 digits, leading 0 allowed) | 5,040 | 5.27 | 7 |

Numbers from playing every code with the same algorithm as the
[online solver](https://playbullsandcows.com/solver/?utm_source=github). The best opening for the
4-digit game is `1023`.

### Python

```python
from solver import solve, score

score("4271", "1234")   # (1, 2): 1 bull, 2 cows
solve("4271")           # ['1023', '2450', '4236', '7135', '4217', '4271']
```

Let it crack a number you think of (pure Python, a few seconds per guess):

```
$ python3 solver.py
Think of a 4-digit number with all different digits, not starting with 0.

Guess 1: 1023   (4536 codes still possible)
  bulls (right digit, right place): 0
  cows (right digit, wrong place):  2
...
```

### JavaScript

```js
const { allCodes, score, filter, bestGuess } = require('./solver.js');
const all = allCodes(4, false);
const left = filter(all, [['1023', 0, 2]]);   // after guess 1023 scored 0 bulls, 2 cows
bestGuess(all, left).guess;                   // the next guess
```

`solver.js` also works in the browser (`window.BCSolver`).

## Play in the terminal

- [`game/bulls_and_cows.py`](game/bulls_and_cows.py): `python3 game/bulls_and_cows.py`
- [`game/bulls-and-cows.js`](game/bulls-and-cows.js): `node game/bulls-and-cows.js`
- [`practice-python-18/cows_and_bulls.py`](practice-python-18/cows_and_bulls.py): the Practice Python
  exercise 18 version, where "cows" are right places and "bulls" right digits (the names are swapped)

## LeetCode 299: Bulls and Cows

Repeated digits allowed, answer as `"xAyB"`. Single pass with a digit balance, O(n):
[Python](leetcode-299/solution.py) · [Java](leetcode-299/Solution.java) · [C++](leetcode-299/solution.cpp) ·
[JavaScript](leetcode-299/solution.js) · [Python with Counter](leetcode-299/get_hint.py)

```
getHint("1807", "7810") → "1A3B"
getHint("1123", "0111") → "1A1B"
```

More about the code, with a step-by-step trace and the classic repeated-digit bugs:
[Bulls and Cows in code](https://playbullsandcows.com/code/?utm_source=github).

## License

MIT. Made by the team behind [Play Bulls & Cows](https://playbullsandcows.com/?utm_source=github), a free
Bulls and Cows game you can play online with a friend by sending a link.
