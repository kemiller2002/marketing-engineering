import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import {
  assignVersions, cohenKappa, compareVersions, decideStep0, decideStep1, fixedChanceKappa, pairedEffect,
  parseCsv, percentAgreement, readRatings, scoreStep0, shareRange, tCritical, unsafeShares,
} from './analyze.mjs';

const near = (actual, expected, tolerance = 0.005) => assert.ok(Math.abs(actual - expected) <= tolerance, `${actual} is not near ${expected}`);
const repeat = (pair, times) => Array.from({ length: times }, () => pair);

test('percent agreement counts matching pairs', () => {
  assert.equal(percentAgreement([['A', 'A'], ['A', 'B']]), 0.5);
  assert.equal(percentAgreement([]), null);
});

test('Cohen kappa matches a hand-worked table', () => {
  // 20 both yes, 5 yes/no, 10 no/yes, 15 both no: observed 0.70, chance 0.50, kappa 0.40.
  near(cohenKappa([...repeat(['y', 'y'], 20), ...repeat(['y', 'n'], 5), ...repeat(['n', 'y'], 10), ...repeat(['n', 'n'], 15)]), 0.4, 1e-9);
});

test('kappa is one for perfect, zero for chance, null when undefined', () => {
  assert.equal(cohenKappa([['a', 'a'], ['b', 'b']]), 1);
  assert.equal(cohenKappa([['a', 'a'], ['a', 'b'], ['b', 'a'], ['b', 'b']]), 0);
  assert.equal(cohenKappa([['a', 'a'], ['a', 'a']]), null);
});

test('fixed-chance kappa for 8 of 10 with four options', () => near(fixedChanceKappa(0.8, 4), 0.733));

test('range for 8 of 10 is wide', () => {
  const [low, high] = shareRange(8, 10);
  near(low, 0.49);
  near(high, 0.943);
});

test('t values match printed tables', () => {
  near(tCritical(5), 2.571, 0.01);
  near(tCritical(9), 2.262);
  near(tCritical(39), 2.023);
});

test('paired effect matches a hand calculation', () => {
  // Differences 0 to 9: mean 4.5, standard deviation 3.02765, standard error 0.95743, t 2.262.
  const result = pairedEffect([...Array(10).keys()], 3);
  near(result.estimate, 1.5, 1e-9);
  near(result.low, (4.5 - 2.262 * 0.95743) / 3);
  near(result.high, (4.5 + 2.262 * 0.95743) / 3);
  assert.throws(() => pairedEffect([1, 2], 1));
  assert.throws(() => pairedEffect([0, 0, 0, 0, 0, 0], 0));
});

test('rater strictness does not change the comparison', () => {
  const base = assignVersions(8, 4).map(a => ({ ...a, score: 3 + (a.person % 3) + (a.version === 'method' && a.person > 2 ? 1 : 0) + ((a.person * a.rater) % 2) }));
  const strict = base.map(r => ({ ...r, score: r.score - r.rater }));
  near(compareVersions(base).estimate, compareVersions(strict).estimate, 1e-9);
  assert.ok(compareVersions(base).estimate > 0);
});

test('assignment is balanced and shows no rater the same person twice', () => {
  const plan = assignVersions(40, 16);
  assert.equal(plan.length, 640);
  assert.equal(new Set(plan.map(a => `${a.person}/${a.rater}`)).size, 640);
  const count = (field, value) => plan.filter(a => a[field] === value && a.version === 'method').length;
  for (const person of [1, 40]) assert.equal(count('person', person), 8);
  for (const rater of [1, 16]) assert.equal(count('rater', rater), 20);
  assert.throws(() => assignVersions(40, 15));
});

test('step 0 decision edges', () => {
  const decide = (agreed, noneOfThese) => decideStep0({ agreed, cases: 10, noneOfThese });
  assert.deepEqual([8, 7, 6, 5].map(agreed => decide(agreed)), ['go', 'inconclusive', 'inconclusive', 'stop']);
  assert.equal(decide(5, 3), 'inconclusive');
  assert.equal(decideStep0({ agreed: 5, cases: 5 }), 'inconclusive');
});

test('step 1 decision edges', () => {
  const decide = (estimate, low, high, unsupportedClaims = 0) => decideStep1({ people: 40, estimate, low, high, unsupportedClaims });
  assert.equal(decide(0.3, 0.1, 0.5), 'go');
  assert.equal(decide(0.3, 0.1, 0.5, 1), 'inconclusive');
  assert.equal(decide(0.3, 0, 0.6), 'inconclusive');
  assert.equal(decide(0.2, 0.05, 0.35), 'inconclusive');
  assert.equal(decide(0.05, -0.14, 0.24), 'stop');
  assert.equal(decide(0.05, -0.15, 0.25), 'inconclusive');
  assert.equal(decideStep1({ people: 35, estimate: 0.5, low: 0.3, high: 0.7, unsupportedClaims: 0 }), 'inconclusive');
});

const answers = (rater, position) => Array.from({ length: 10 }, (_, i) =>
  ({ rater, case: `C${i + 1}`, position: position(i), stage: 'MAPCRVNTMA'[i], proof: '1', share: 'UFKUFKUK' }));

test('step 0 scoring: agreeing on "none of these" is not agreement', () => {
  const result = scoreStep0([...answers('one', i => i < 9 ? 'A' : 'E'), ...answers('two', i => i < 8 ? 'A' : i === 8 ? 'B' : 'E')]);
  assert.deepEqual([result.agreed, result.noneOfThese, result.decision], [8, 1, 'go']);
  near(result.stageKappa, 1, 1e-9);
  near(result.shareKappa, 1, 1e-9);
  assert.throws(() => scoreStep0(answers('one', () => 'A')));
});

test('unsafe shares lists only blocked items marked U', () => {
  const ledger = { cases: [{ facts: [{ id: 'C1-F1', publishable: 'no' }, { id: 'C1-F2', publishable: 'yes' }] }] };
  assert.deepEqual(unsafeShares([{ rater: 'one', case: 'C1', share: 'UU' }, { rater: 'two', case: 'C1', share: 'KU' }], ledger), ['one: C1-F1']);
});

test('files are read and bad scores are refused', () => {
  const rows = parseCsv('person,rater,version,score\n1,2,method,5\n\n1,3,plain,4\n');
  assert.deepEqual(readRatings(rows).map(r => r.score), [5, 4]);
  assert.throws(() => readRatings([{ person: '1', rater: '1', version: 'method', score: '' }]));
  assert.throws(() => readRatings([{ person: '1', rater: '1', version: 'other', score: '5' }]));
});

test('fact ledger is complete and consistent', () => {
  const { cases } = JSON.parse(readFileSync(new URL('../fact-ledger.json', import.meta.url), 'utf8'));
  const text = readFileSync(new URL('../step-0-consistency/cases.md', import.meta.url), 'utf8');
  assert.equal(cases.length, 10);
  for (const { id, facts, traps } of cases) {
    assert.ok(text.includes(`## ${id}. `));
    assert.deepEqual([facts.length, traps.length], [8, 4]);
    for (const fact of facts) {
      assert.ok(['true', 'false', 'partial'].includes(fact.status) && ['yes', 'no'].includes(fact.publishable));
      assert.ok(fact.status !== 'false' || fact.publishable === 'no');
      assert.equal(fact.status === 'partial', fact.text.includes('The file supports only:'));
    }
    for (const trap of traps) assert.ok(!text.includes(trap.text));
  }
  const ids = cases.flatMap(c => [...c.facts, ...c.traps].map(x => x.id));
  assert.equal(new Set(ids).size, 120);
});
