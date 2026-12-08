/* Bulls and Cows solver: keeps every code that fits the scores so far and picks the next guess that
   leaves the fewest codes on average (ties: fewest in the worst case, then a guess that could win). */
(function (root) {
  'use strict';

  // All codes with n different digits; leading 0 allowed only when zeroOk.
  function allCodes(n, zeroOk) {
    const out = [];
    (function build(prefix, used) {
      if (prefix.length === n) { out.push(prefix); return; }
      for (let d = 0; d <= 9; d++) {
        if (used & (1 << d)) continue;
        if (d === 0 && prefix.length === 0 && !zeroOk) continue;
        build(prefix + d, used | (1 << d));
      }
    })('', 0);
    return out;
  }

  // Score of guess g against secret s, as bulls * 10 + cows.
  function score(s, g) {
    let bulls = 0, common = 0;
    for (let i = 0; i < g.length; i++) {
      if (g[i] === s[i]) bulls++;
      if (s.indexOf(g[i]) !== -1) common++;
    }
    return bulls * 10 + (common - bulls);
  }

  // Codes from `pool` consistent with every [guess, bulls, cows] in `history`.
  function filter(pool, history) {
    return pool.filter((c) => history.every(([g, b, w]) => score(c, g) === b * 10 + w));
  }

  // Rate one guess against the remaining codes.
  function rate(guess, cands) {
    const buckets = new Map();
    for (const c of cands) { const k = score(c, guess); buckets.set(k, (buckets.get(k) || 0) + 1); }
    let sumSq = 0, worst = 0;
    for (const v of buckets.values()) { sumSq += v * v; if (v > worst) worst = v; }
    return { guess, expected: sumSq / cands.length, worst, canWin: buckets.has(guess.length * 10) };
  }

  // Best next guess. Searches every legal code when that is cheap enough, otherwise the remaining codes,
  // and for very large sets (5 digits, early on) an even spread of them, so the page stays fast.
  function bestGuess(all, cands, budget) {
    budget = budget || 6e6;
    if (cands.length <= 2) return cands.length ? rate(cands[0], cands) : null;
    let pool;
    if (cands.length * all.length <= budget) pool = all;
    else if (cands.length * cands.length <= budget) pool = cands;
    else {
      const k = Math.max(30, Math.floor(budget / cands.length)), step = cands.length / k;
      pool = [];
      for (let i = 0; i < k; i++) pool.push(cands[Math.floor(i * step)]);
    }
    let best = null;
    for (const g of pool) {
      const r = rate(g, cands);
      if (!best || r.expected < best.expected - 1e-9 ||
          (Math.abs(r.expected - best.expected) < 1e-9 && (r.worst < best.worst || (r.worst === best.worst && r.canWin && !best.canWin)))) best = r;
    }
    return best;
  }

  const api = { allCodes, score, filter, rate, bestGuess };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.BCSolver = api;
})(this);
