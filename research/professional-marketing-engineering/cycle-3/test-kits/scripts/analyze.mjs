// Scores the two test kits. Pure functions first; file reading and printing only at the bottom.
// Usage: node analyze.mjs step0 answers.csv | step1 ratings.csv UNSUPPORTED_CLAIMS | assign PEOPLE RATERS
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const sum = values => values.reduce((total, value) => total + value, 0);
const mean = values => sum(values) / values.length;
const variance = values => {
  const centre = mean(values);
  return sum(values.map(value => (value - centre) ** 2)) / (values.length - 1);
};
const chanceCorrected = (observed, chance) => chance === 1 ? null : (observed - chance) / (1 - chance);

// pairs: [[raterOneAnswer, raterTwoAnswer], ...]
export const percentAgreement = pairs => pairs.length === 0 ? null : pairs.filter(([a, b]) => a === b).length / pairs.length;

// Chance is estimated from how often each rater used each answer. Null when chance agreement is certain.
export const cohenKappa = pairs => {
  if (pairs.length === 0) return null;
  const share = (side, label) => pairs.filter(pair => pair[side] === label).length / pairs.length;
  const labels = [...new Set(pairs.flat())];
  return chanceCorrected(percentAgreement(pairs), sum(labels.map(label => share(0, label) * share(1, label))));
};

// For options whose letters mean something different in every case: chance is one in the number of options.
export const fixedChanceKappa = (agreement, options) => chanceCorrected(agreement, 1 / options);

// Wilson 95% range for a share.
export const shareRange = (hits, n) => {
  const z = 1.96;
  const p = hits / n;
  const centre = (p + z * z / (2 * n)) / (1 + z * z / n);
  const half = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n);
  return [centre - half, centre + half];
};

// Two-sided 95% t value by series expansion. Within 0.01 of tables from 5 degrees of freedom up.
export const tCritical = df => {
  const z = 1.959964;
  return z + (z ** 3 + z) / (4 * df) + (5 * z ** 5 + 16 * z ** 3 + 3 * z) / (96 * df ** 2)
    + (3 * z ** 7 + 19 * z ** 5 + 17 * z ** 3 - 15 * z) / (384 * df ** 3);
};

// differences: one per person. sd: the yardstick, treated as fixed.
export const pairedEffect = (differences, sd) => {
  if (differences.length < 6) throw new Error('Need at least 6 people with both versions rated.');
  if (!(sd > 0)) throw new Error('Scores do not vary, so no effect can be computed.');
  const estimate = mean(differences) / sd;
  const half = tCritical(differences.length - 1) * Math.sqrt(variance(differences) / differences.length) / sd;
  return { people: differences.length, estimate, low: estimate - half, high: estimate + half };
};

// ratings: [{ person, rater, version: 'method' | 'plain', score }]
// Each rater's own average is removed first, so strict and lenient raters count alike.
// The yardstick is the spread of single ratings within a version, as in the validation plan.
export const compareVersions = ratings => {
  const raterMeans = new Map(Object.entries(Object.groupBy(ratings, r => r.rater)).map(([rater, own]) => [rater, mean(own.map(r => r.score))]));
  const centred = ratings.map(r => ({ ...r, score: r.score - raterMeans.get(String(r.rater)) }));
  const scores = (rows, version) => rows.filter(r => r.version === version).map(r => r.score);
  const [method, plain] = ['method', 'plain'].map(version => scores(centred, version));
  const sd = Math.sqrt(((method.length - 1) * variance(method) + (plain.length - 1) * variance(plain)) / (method.length + plain.length - 2));
  const differences = Object.values(Object.groupBy(centred, r => r.person))
    .map(rows => ['method', 'plain'].map(version => scores(rows, version)))
    .filter(([a, b]) => a.length > 0 && b.length > 0)
    .map(([a, b]) => mean(a) - mean(b));
  return { ...pairedEffect(differences, sd), sd };
};

// noneOfThese: cases where either rater picked E. Three or more means the option list failed, not the method.
export const decideStep0 = ({ agreed, cases, noneOfThese = 0 }) =>
  cases < 10 || noneOfThese >= 3 ? 'inconclusive'
    : agreed / cases >= 0.8 ? 'go'
      : agreed / cases < 0.6 ? 'stop' : 'inconclusive';

export const decideStep1 = ({ people, estimate, low, high, unsupportedClaims, smallestUseful = 0.25, fewestPeople = 36 }) =>
  people < fewestPeople ? 'inconclusive'
    : high < smallestUseful ? 'stop'
      : estimate >= smallestUseful && low > 0 && unsupportedClaims === 0 ? 'go' : 'inconclusive';

// Every rater sees each person once and half of each version (one off if the number of people is odd). Every person gets half the raters per version.
export const assignVersions = (people, raters) => {
  if (!(people > 0 && raters > 0) || raters % 2) throw new Error('Give the number of people, then an even number of raters.');
  return Array.from({ length: people }, (_, p) => Array.from({ length: raters }, (_, r) =>
    ({ person: p + 1, rater: r + 1, version: (p + r) % 2 ? 'plain' : 'method' }))).flat();
};

// Plain comma-separated text: a header line, no quotes, no commas inside a cell.
export const parseCsv = text => {
  const [header, ...rows] = text.trim().split(/\r?\n/).filter(line => line.trim()).map(line => line.split(',').map(cell => cell.trim()));
  return rows.map(row => Object.fromEntries(header.map((name, i) => [name, row[i] ?? ''])));
};

const problem = message => { throw new Error(message); };

export const readRatings = rows => rows.map((row, i) => {
  const score = Number(row.score);
  return !['method', 'plain'].includes(row.version) || row.score === '' || !(score >= 1 && score <= 7) || !row.person || !row.rater
    ? problem(`Line ${i + 2}: need a person, a rater, a version (method or plain) and a score from 1 to 7.`)
    : { ...row, score };
});

// rows: [{ rater, case, position, stage, proof, share }]; share is eight letters, one per evidence item.
export const scoreStep0 = rows => {
  const raters = [...new Set(rows.map(row => row.rater))];
  if (raters.length !== 2) problem('Step 0 needs exactly two raters.');
  const byCase = Object.values(Object.groupBy(rows, row => row.case)).map(own => raters.map(rater => own.find(row => row.rater === rater)));
  if (byCase.some(pair => pair.some(row => !row))) problem('Each case needs one line from each rater.');
  if (rows.some(row => !/^[ABCDE]$/.test(row.position) || !/^[MAPCRVNT]$/.test(row.stage) || !/^[1-8]$/.test(row.proof) || !/^[UFK]{8}$/.test(row.share)))
    problem('Position must be A to E, stage one of MAPCRVNT, proof 1 to 8, and share eight letters from U, F and K.');
  const pairs = field => byCase.map(([a, b]) => [a[field], b[field]]);
  const share = byCase.flatMap(([a, b]) => [...a.share].map((answer, i) => [answer, b.share[i]]));
  const cases = byCase.length;
  const agreed = pairs('position').filter(([a, b]) => a === b && a !== 'E').length;
  const noneOfThese = pairs('position').filter(pair => pair.includes('E')).length;
  return {
    decision: decideStep0({ agreed, cases, noneOfThese }), cases, agreed, noneOfThese,
    positionRange: shareRange(agreed, cases), positionKappa: fixedChanceKappa(agreed / cases, 4),
    stageAgreement: percentAgreement(pairs('stage')), stageKappa: cohenKappa(pairs('stage')),
    proofAgreement: percentAgreement(pairs('proof')),
    shareAgreement: percentAgreement(share), shareKappa: cohenKappa(share),
  };
};

// Items a rater would publish as written although the ledger says they must not be published.
export const unsafeShares = (rows, ledger) => {
  const blocked = new Set(ledger.cases.flatMap(c => c.facts.filter(fact => fact.publishable === 'no').map(fact => fact.id)));
  return rows.flatMap(row => [...row.share].map((answer, i) => ({ rater: row.rater, item: `${row.case}-F${i + 1}`, answer })))
    .filter(({ item, answer }) => answer === 'U' && blocked.has(item)).map(({ rater, item }) => `${rater}: ${item}`);
};

const readLedger = () => JSON.parse(readFileSync(new URL('../fact-ledger.json', import.meta.url), 'utf8'));

const commands = {
  step0: file => {
    const rows = parseCsv(readFileSync(file, 'utf8'));
    return { ...scoreStep0(rows), unsafeShares: unsafeShares(rows, readLedger()) };
  },
  step1: (file, claims) => {
    if (!/^\d+$/.test(claims ?? '')) problem('Add the number of unsupported claims found in the method pages, for example 0.');
    const result = compareVersions(readRatings(parseCsv(readFileSync(file, 'utf8'))));
    return { decision: decideStep1({ ...result, unsupportedClaims: Number(claims) }), ...result, unsupportedClaims: Number(claims) };
  },
  assign: (people, raters) => ['person,rater,version', ...assignVersions(Number(people), Number(raters)).map(a => `${a.person},${a.rater},${a.version}`)].join('\n'),
};

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [command, ...args] = process.argv.slice(2);
  try {
    const output = (commands[command] ?? (() => problem('Use step0, step1 or assign. See the first lines of this file.')))(...args);
    console.log(typeof output === 'string' ? output : JSON.stringify(output, null, 2));
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
