// Bulls and Cows in the terminal. Run: node bulls-and-cows.js
const readline = require("readline/promises");

function makeSecret(n = 4) {
  const digits = [..."0123456789"];
  do {
    for (let i = digits.length - 1; i > 0; i--) {      // shuffle the 10 digits
      const j = Math.floor(Math.random() * (i + 1));
      [digits[i], digits[j]] = [digits[j], digits[i]];
    }
  } while (digits[0] === "0");                         // can't start with 0
  return digits.slice(0, n).join("");
}

function score(secret, guess) {                        // digits never repeat here
  let bulls = 0, cows = 0;
  for (let i = 0; i < guess.length; i++) {
    if (guess[i] === secret[i]) bulls++;
    else if (secret.includes(guess[i])) cows++;
  }
  return [bulls, cows];
}

async function play(n = 4) {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  const secret = makeSecret(n);
  console.log(`I'm thinking of a ${n}-digit number. All its digits are different.`);
  let guesses = 0;
  while (true) {
    const guess = (await rl.question("Your guess: ")).trim();
    if (!/^[0-9]+$/.test(guess) || guess.length !== n || new Set(guess).size !== n) {
      console.log(`Type ${n} different digits.`);
      continue;
    }
    guesses++;
    const [bulls, cows] = score(secret, guess);
    if (bulls === n) break;
    console.log(`Bulls: ${bulls}  Cows: ${cows}`);
  }
  console.log(guesses > 1 ? `You cracked it in ${guesses} guesses!` : "First try!");
  rl.close();
}

play();
