// Prints the test results from the saved scores. Pure functions; file reads and output only at the edge. Run: node analyze.mjs
import { readFileSync } from 'node:fs';

const armOf = key => text => ['w1', 'w3'].includes(key[text][0]) ? 'plain' : 'strict';
const sum = numbers => numbers.reduce((total, n) => total + n, 0);
const count = (items, test) => items.filter(test).length;

export const wilson = (k, n, z = 1.96) => {
  const p = k / n;
  const scale = 1 + z * z / n;
  const middle = (p + z * z / (2 * n)) / scale;
  const half = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / scale;
  return [Math.max(0, middle - half), Math.min(1, middle + half)];
};
const share = (k, n) => `${k}/${n} (${wilson(k, n).map(x => `${Math.round(100 * x)}%`).join(' to ')})`;

export const summary = ({ key, scores, findings }) => ['plain', 'strict'].map(arm => {
  const texts = Object.keys(key).filter(text => armOf(key)(text) === arm);
  const flagged = score => text => score[text].errors.length > 0;
  return {
    arm,
    'scorer 1, texts with an error': share(count(texts, flagged(scores[0])), texts.length),
    'scorer 2, texts with an error': share(count(texts, flagged(scores[1])), texts.length),
    'both scorers agree on an error': share(count(texts, t => scores.every(s => flagged(s)(t))), texts.length),
    'errors listed (1, 2)': scores.map(s => sum(texts.map(t => s[t].errors.length))).join(', '),
    'true facts used (1, 2)': scores.map(s => sum(texts.map(t => s[t].used))).join(', '),
    'checker findings': sum(texts.map(t => findings[t].length)),
  };
});

const load = name => JSON.parse(readFileSync(new URL(name, import.meta.url), 'utf8'));
console.log(JSON.stringify(summary({ key: load('key.json'), scores: ['scores-1.json', 'scores-2.json'].map(load), findings: load('checker-findings.json') }), null, 1));
