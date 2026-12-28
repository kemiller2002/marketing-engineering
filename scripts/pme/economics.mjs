// Career economics model for PME cycle 2 (WI-0069): pure functions plus a named input table.
// "low" is the unfavorable value and "high" the favorable one, so low can be the larger number for a cost.
// Usage: node scripts/pme/economics.mjs prints the tables used in cycle-2/career-economics-model.md.
import { pathToFileURL } from 'node:url';

const input = (low, base, high, unit, basis) => ({ low, base, high, unit, basis });

// The inputs published in cycle 1. Application time is split into form time and tailoring time (same totals).
export const cycle1Inputs = {
  annualPay: input(82460, 135980, 214670, 'USD', 'J-21: 10th percentile, median, 90th'),
  taxRate: input(0.3, 0.3, 0.3, 'share', 'J-02'),
  years: input(3, 3, 3, 'years', 'J-02'),
  discountRate: input(0.05, 0.05, 0.05, 'share', 'J-02'),
  moveRaise: input(0.012, 0.05, 0.139, 'share of pay', 'low J-01, base assumption, high J-02 (2025 version)'),
  weeksSaved: input(5, 13.1, 26, 'weeks', 'base J-22, others assumption'),
  discoveryHours: input(0, 0, 0, 'hours', 'omitted in cycle 1'),
  formHours: input(0.25, 0.15, 0.1, 'hours', 'assumption'),
  tailoringHours: input(1, 0.6, 0.4, 'hours', 'assumption'),
  quickInterviewRate: input(0.01035, 0.0207, 0.026, 'share', 'base and high J-29, low assumption'),
  tailoredInterviewRate: input(0.0207, 0.0423, 0.08, 'share', 'low and base J-29, high assumption'),
  coldOfferRate: input(0.03, 0.06, 0.16, 'share', 'base J-27, others assumption'),
  referredInterviewRate: input(0.055, 0.103, 0.4, 'share', 'low assumption, base J-27 plus J-28, high J-27'),
  referredOfferRate: input(0.1, 0.16, 0.2, 'share', 'low assumption, base J-27, high J-28'),
  askHours: input(1.5, 1, 0.5, 'hours', 'assumption'),
  referralChance: input(0.2, 0.4, 0.7, 'share', 'assumption'),
  interviewHours: input(8, 5, 3, 'hours', 'assumption'),
  attemptGain: input(0.0025, 0.034, 0.067, 'share of pay', 'J-02 (2025 version)'),
  backlashRisk: input(0.038, 0.019, 0, 'share', 'base J-02 (2025 version), others assumption'),
  negotiationHours: input(6, 3, 2, 'hours', 'assumption'),
  practiceLift: input(0, 0.1, 0.25, 'share', 'assumption'),
  practiceHours: input(15, 8, 5, 'hours', 'assumption'),
  practiceRounds: input(1, 3, 5, 'rounds', 'assumption'),
};

export const inputs = {
  ...cycle1Inputs,
  moveRaise: input(0.012, 0.05, 0.127, 'share of pay', 'low J-01, base assumption, high borrowed from J-02'),
  discoveryHours: input(1.13, 0.33, 0.11, 'hours', 'low J-07 times J-30 share, high cycle 1 form time times J-30 ratio, base assumption (about the geometric midpoint)'),
  formHours: input(0.52, 0.15, 0.1, 'hours', 'low J-31, others assumption'),
  attemptGain: input(0, 0.055, 0.127, 'share of pay', 'J-02: low from the interval around the measured effect, base 42% times 13%, high instrumental estimate'),
  backlashRisk: input(0.065, 0.019, 0, 'share', 'low J-02 (what workers fear), base J-02 (2025 version only), high assumption'),
  encouragementGain: input(0, 0.01, 0.02, 'share of pay', 'J-02: measured effect per offer holder and its approximate 95% interval, floored at zero'),
  acceptedShare: input(0.59, 0.59, 1, 'share', 'J-02: share of offer holders who accepted an offer; high assumption'),
  encouragementAttempts: input(0.079, 0.079, 0.079, 'share', 'J-02'),
  encouragementHours: input(0.5, 0.25, 0.1, 'hours', 'assumption'),
};

const mapValues = (object, f) => Object.fromEntries(Object.entries(object).map(([key, value]) => [key, f(value, key)]));
export const at = level => table => mapValues(table, entry => entry[level]);

// Value of pay and time
const sum = values => values.reduce((total, value) => total + value, 0);
export const annuity = ({ years, discountRate }) => sum(Array.from({ length: years }, (_, year) => (1 + discountRate) ** -year));
export const presentValue = p => annualGain => annualGain * (1 - p.taxRate) * annuity(p);
export const afterTaxWage = p => p.annualPay / 2080 * (1 - p.taxRate);
export const offerValue = {
  employed: p => presentValue(p)(p.moveRaise * p.annualPay),
  unemployed: p => p.weeksSaved * p.annualPay / 52 * (1 - p.taxRate),
};

// Hours per offer = fixed + perDiscoveryHour * discoveryHours, so every comparison between channels is a pair of straight lines.
const channel = (applicationHours, interviewRate, offerRate, findsPerApplication = 1) => p => ({
  fixed: (applicationHours(p) + p[interviewRate] * p.interviewHours) / (p[interviewRate] * p[offerRate]),
  perDiscoveryHour: findsPerApplication / (p[interviewRate] * p[offerRate]),
});
const tailoredHours = p => p.formHours + p.tailoringHours;
const referralHours = p => p.askHours / p.referralChance + tailoredHours(p);
export const channels = {
  quick: channel(p => p.formHours, 'quickInterviewRate', 'coldOfferRate'),
  tailored: channel(tailoredHours, 'tailoredInterviewRate', 'coldOfferRate'),
  referral: channel(referralHours, 'referredInterviewRate', 'referredOfferRate'),
  // Same channel, but a role must be found for every ask, including the asks that fail.
  referralPerAsk: p => channel(referralHours, 'referredInterviewRate', 'referredOfferRate', 1 / p.referralChance)(p),
};
export const hoursPerOffer = name => p => {
  const { fixed, perDiscoveryHour } = channels[name](p);
  return fixed + perDiscoveryHour * p.discoveryHours;
};
export const returnPerHour = (name, status = 'employed') => p => offerValue[status](p) / hoursPerOffer(name)(p);

// Which of two channels needs fewer hours per offer, and over what discovery times (hours, from zero up).
export const leadRanges = (first, second) => p => {
  const [a, b] = [channels[first](p), channels[second](p)];
  const leaderAtZero = a.fixed <= b.fixed ? first : second;
  const leaderAtLength = a.perDiscoveryHour <= b.perDiscoveryHour ? first : second;
  return leaderAtZero === leaderAtLength
    ? { leader: leaderAtZero, until: Infinity, then: null }
    : { leader: leaderAtZero, until: (b.fixed - a.fixed) / (a.perDiscoveryHour - b.perDiscoveryHour), then: leaderAtLength };
};
// Tailoring wins once finding plus form time exceeds this. Interview hours and offer rates cancel out.
export const tailoringThreshold = ({ tailoringHours, quickInterviewRate, tailoredInterviewRate }) =>
  tailoredInterviewRate > quickInterviewRate ? tailoringHours / (tailoredInterviewRate / quickInterviewRate - 1) : Infinity;
// Discovery time at which a channel pays exactly the after-tax wage.
export const wageThreshold = (name, status = 'employed') => p => {
  const { fixed, perDiscoveryHour } = channels[name](p);
  return (offerValue[status](p) / afterTaxWage(p) - fixed) / perDiscoveryHour;
};
// When openings, not hours, are scarce: what each extra hour spent tailoring an opening already found returns.
export const marginalTailoringReturn = (status = 'employed') => p => {
  const extraInterviews = p.tailoredInterviewRate - p.quickInterviewRate;
  return extraInterviews * p.coldOfferRate * offerValue[status](p) / (p.tailoringHours + extraInterviews * p.interviewHours);
};

// Negotiation is conditional on holding an offer, so it is never ranked against search channels.
export const negotiation = (status = 'employed') => p => {
  const value = presentValue(p)(p.attemptGain * p.annualPay) - p.backlashRisk * offerValue[status](p);
  return { value, perHour: value / p.negotiationHours };
};
export const encouragement = p => {
  const value = presentValue(p)(p.encouragementGain * p.annualPay) * p.acceptedShare;
  const hours = p.encouragementHours + p.encouragementAttempts * p.negotiationHours;
  return { value, hours, perHour: value / hours };
};
// Conditional on having interviews from referrals (or cold ones, by passing coldOfferRate).
export const practiceReturn = (offerRate = 'referredOfferRate', status = 'employed') => p =>
  p.practiceRounds * p[offerRate] * p.practiceLift * offerValue[status](p) / p.practiceHours;

// Association only: pay gain if log pay grows faster by growthPerYear, starting level equal (J-17).
export const fasterGrowthValue = p => growthPerYear =>
  p.annualPay * (1 - p.taxRate) * sum(Array.from({ length: p.years }, (_, year) => (Math.exp(growthPerYear * year) - 1) * (1 + p.discountRate) ** -year));

export const oneWay = metric => table => Object.entries(table)
  .filter(([, entry]) => entry.low !== entry.high)
  .map(([name, entry]) => ({ name, low: metric({ ...at('base')(table), [name]: entry.low }), high: metric({ ...at('base')(table), [name]: entry.high }) }));

// Repeatable random draws. They test the model against our own ranges and are not real-world probabilities.
const random = seed => { // mulberry32
  const step = Math.imul((seed + 0x6d2b79f5) ^ ((seed + 0x6d2b79f5) >>> 15), 1 | (seed + 0x6d2b79f5));
  const mixed = (step + Math.imul(step ^ (step >>> 7), 61 | step)) ^ step;
  return ((mixed ^ (mixed >>> 14)) >>> 0) / 4294967296;
};
export const triangular = u => ({ low, base, high }) => {
  const [min, max] = [Math.min(low, high), Math.max(low, high)];
  if (min === max) return base;
  const peak = (base - min) / (max - min);
  return u < peak ? min + Math.sqrt(u * (max - min) * (base - min)) : max - Math.sqrt((1 - u) * (max - min) * (max - base));
};
export const draw = table => index => mapValues(table, (entry, name) => triangular(random(index * 1000 + Object.keys(table).indexOf(name)))(entry));
export const shareOfDraws = (table, count) => holds => Array.from({ length: count }, (_, i) => draw(table)(i + 1)).filter(holds).length / count;

const minutes = hours => Number.isFinite(hours) ? Math.round(hours * 600) / 10 : 'always';
const round = value => Math.round(value);
const main = () => {
  const base = at('base')(inputs);
  const names = Object.keys(channels);
  const pairs = [['quick', 'tailored'], ['quick', 'referral'], ['quick', 'referralPerAsk'], ['tailored', 'referral'], ['tailored', 'referralPerAsk']];
  const byChannel = f => Object.fromEntries(names.map(name => [name, f(name)]));
  console.table([0, 10, 20, 30, 45, 60, 68].map(m => ({ minutes: m, ...byChannel(name => round(returnPerHour(name)({ ...base, discoveryHours: m / 60 }))) })));
  console.table([0, 10, 20, 30, 45, 60, 68].map(m => ({ minutes: m, ...byChannel(name => round(hoursPerOffer(name)({ ...base, discoveryHours: m / 60 }))) })));
  console.table(['low', 'base', 'high'].map(level => ({ level, ...byChannel(name => `${round(hoursPerOffer(name)(at(level)(inputs)))} h, $${round(returnPerHour(name)(at(level)(inputs)))}, $${round(returnPerHour(name, 'unemployed')(at(level)(inputs)))}` ) })));
  const switchText = pair => p => { const r = leadRanges(...pair)(p); return r.then ? `${r.leader} to ${minutes(r.until)}, then ${r.then}` : `${r.leader} always`; };
  console.log(pairs.map(pair => `${pair.join(' v ')}: ${switchText(pair)(base)}`).join('\n'));
  pairs.forEach(pair => { console.log(pair.join(' v ')); console.table(oneWay(switchText(pair))(inputs).filter(r => r.low !== switchText(pair)(base) || r.high !== switchText(pair)(base))); });
  console.log('wage', afterTaxWage(base), 'wage thresholds (min)', byChannel(name => minutes(wageThreshold(name)(base))), 'tailoring threshold (min)', minutes(tailoringThreshold(base)), 'at 1.6x', minutes(tailoringThreshold({ ...base, tailoredInterviewRate: base.quickInterviewRate * 1.6 })));
  ['quick', 'tailored', 'referralPerAsk'].forEach(name => { console.log(`one-way return, ${name}`); console.table(oneWay(returnPerHour(name))(inputs).map(r => ({ ...r, low: round(r.low), high: round(r.high) })).filter(r => r.low !== r.high)); });
  console.log('marginal tailoring', ['employed', 'unemployed'].map(s => round(marginalTailoringReturn(s)(base))));
  ['low', 'base', 'high'].forEach(level => { const p = at(level)(inputs); console.log(level, 'try', mapValues(negotiation()(p), round), 'try, unemployed', mapValues(negotiation('unemployed')(p), round), 'encouraged', mapValues(encouragement(p), value => Math.round(value * 100) / 100)); });
  console.table(oneWay(p => round(negotiation()(p).value))(inputs).filter(r => r.low !== r.high));
  console.table(oneWay(p => round(encouragement(p).value))(inputs).filter(r => r.low !== r.high));
  console.log('practice', round(practiceReturn()(base)), round(practiceReturn('coldOfferRate')(base)), 'networking 1 SD', [0.045, 0.045 - 1.96 * 0.017, 0.045 + 1.96 * 0.017].map(b => fasterGrowthValue(base)(b * 0.46)).map(v => [round(v), round(v / afterTaxWage(base))]));
  console.table([0, 0.11, 0.33, 0.58, 1.13].map(d => {
    const share = shareOfDraws({ ...inputs, discoveryHours: input(d, d, d) }, 20000);
    const leads = (a, b) => share(p => hoursPerOffer(a)(p) < hoursPerOffer(b)(p));
    return { minutes: minutes(d), quickOverTailored: leads('quick', 'tailored'), referralOverQuick: leads('referral', 'quick'), perAskOverQuick: leads('referralPerAsk', 'quick'), referralOverTailored: leads('referral', 'tailored'), perAskOverTailored: leads('referralPerAsk', 'tailored') };
  }));
};
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main();
