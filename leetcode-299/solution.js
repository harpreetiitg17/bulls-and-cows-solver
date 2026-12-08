var getHint = function (secret, guess) {
  let bulls = 0, cows = 0;
  const balance = new Array(10).fill(0);
  for (let i = 0; i < secret.length; i++) {
    const s = +secret[i], g = +guess[i];
    if (s === g) {
      bulls++;
      continue;
    }
    if (balance[s] < 0) cows++;
    if (balance[g] > 0) cows++;
    balance[s]++;
    balance[g]--;
  }
  return `${bulls}A${cows}B`;
};
