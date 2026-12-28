import test from 'node:test';
import assert from 'node:assert/strict';
import { afterTaxWage, at, cycle1Inputs, encouragement, fasterGrowthValue, hoursPerOffer, inputs, leadRanges, marginalTailoringReturn, negotiation, oneWay, practiceReturn, returnPerHour, shareOfDraws, tailoringThreshold, triangular, wageThreshold } from './economics.mjs';

const published = at('base')(cycle1Inputs);
const base = at('base')(inputs);
const dollars = value => Math.round(value);
const near = (actual, expected, tolerance) => assert.ok(Math.abs(actual - expected) <= tolerance, `${actual} is not within ${tolerance} of ${expected}`);

test('cycle 1 base figures return when discovery time is zero', () => {
  const row = name => [hoursPerOffer(name)(published), returnPerHour(name)(published), returnPerHour(name, 'unemployed')(published)].map(dollars);
  assert.deepEqual(row('quick'), [204, 67, 117]); // published as 118; the exact value is 117.49
  assert.deepEqual(row('tailored'), [379, 36, 63]);
  assert.deepEqual(row('referral'), [228, 60, 105]);
  assert.deepEqual([negotiation()(published).perHour, negotiation('unemployed')(published).perHour].map(dollars), [2998, 2933]);
  assert.deepEqual([practiceReturn()(published), practiceReturn('referredOfferRate', 'unemployed')(published), practiceReturn('coldOfferRate')(published)].map(dollars), [82, 144, 31]);
  near(afterTaxWage(published), 45.76, 0.01);
});
test('cycle 1 low and high hours per offer return', () => {
  const hours = level => ['quick', 'tailored', 'referral'].map(name => dollars(hoursPerOffer(name)(at(level)(cycle1Inputs))));
  assert.deepEqual(hours('low'), [1072, 2280, 1671]);
  assert.deepEqual(hours('high'), [43, 58, 30]);
});
test('the reviewer table for added discovery time returns (R-O04)', () => {
  const row = hours => ['quick', 'tailored', 'referral'].map(name => dollars(returnPerHour(name)({ ...published, discoveryHours: hours })));
  assert.deepEqual([0.25, 0.5, 1, 4.5].map(row), [[34, 29, 56], [22, 24, 53], [13, 18, 47], [4, 6, 27]]);
});
test('channels tie at the edge of a lead range', () => {
  for (const pair of [['quick', 'tailored'], ['quick', 'referral'], ['quick', 'referralPerAsk']]) {
    const range = leadRanges(...pair)(base);
    const tied = { ...base, discoveryHours: range.until };
    assert.equal(range.leader, 'quick');
    near(hoursPerOffer(pair[0])(tied), hoursPerOffer(pair[1])(tied), 1e-6);
  }
  assert.deepEqual(leadRanges('tailored', 'referral')(base), { leader: 'referral', until: Infinity, then: null });
});
test('the tailoring rule equals the full model and never favors tailoring without an uplift', () => {
  near(tailoringThreshold(base) - base.formHours, leadRanges('quick', 'tailored')(base).until, 1e-9);
  assert.equal(tailoringThreshold({ ...base, tailoredInterviewRate: base.quickInterviewRate }), Infinity);
});
test('a channel pays the after-tax wage at its wage threshold', () => {
  const p = { ...base, discoveryHours: wageThreshold('referralPerAsk')(base) };
  near(returnPerHour('referralPerAsk')(p), afterTaxWage(p), 1e-9);
});
test('both negotiation framings are reported and differ', () => {
  assert.equal(dollars(negotiation()(base).value), 14711);
  assert.equal(dollars(encouragement(base).value), 1606);
  assert.equal(dollars(marginalTailoringReturn()(base)), 25);
  assert.equal(fasterGrowthValue(base)(0), 0);
});
test('sensitivity covers every input that varies, including discovery time', () => {
  const names = oneWay(returnPerHour('quick'))(inputs).map(({ name }) => name);
  assert.ok(names.includes('discoveryHours') && names.includes('formHours'));
  assert.ok(!names.includes('years'));
});
test('every input names its basis and stays in order from unfavorable to favorable', () => {
  for (const [name, { low, base: middle, high, basis }] of Object.entries(inputs)) {
    assert.ok(/J-\d\d|assumption/.test(basis), name);
    assert.ok((low <= middle && middle <= high) || (low >= middle && middle >= high), name);
  }
});
test('random draws are repeatable, in range and match the cycle 1 shares', () => {
  const range = { low: 3, base: 2, high: 0 };
  assert.deepEqual([0, 0.5, 1].map(u => triangular(u)(range)).map(value => value >= 0 && value <= 3), [true, true, true]);
  const share = shareOfDraws(cycle1Inputs, 20000);
  const leads = (a, b) => share(p => hoursPerOffer(a)(p) < hoursPerOffer(b)(p));
  near(leads('referral', 'quick'), 0.58, 0.02);
  near(leads('quick', 'tailored'), 0.96, 0.02);
  near(leads('referral', 'tailored'), 0.85, 0.02);
});
