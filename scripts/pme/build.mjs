// Effects at the edge: reads sources/*.json and hypotheses.json, writes missing canonical records and the two readable views.
// Existing canonical records are never rewritten, because Praxis provenance lives inside them.
// Usage: node scripts/pme/build.mjs [--check]
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { hypothesesPage, hypothesisFile, hypothesisProblems, hypothesisRecord } from './hypotheses.mjs';
import { duplicates, evidenceRecord, fileName, problems, registerPage, studies } from './registry.mjs';

const root = 'research/professional-marketing-engineering';
const { titles, agents } = JSON.parse(readFileSync('scripts/pme/streams.json', 'utf8'));
const agentOf = key => agents[key.split('-')[0]];
const sources = readdirSync(`${root}/sources`).filter(name => name.endsWith('.json')).sort()
  .flatMap(name => JSON.parse(readFileSync(`${root}/sources/${name}`, 'utf8')));
const hypotheses = JSON.parse(readFileSync('scripts/pme/hypotheses.json', 'utf8'));
const distinct = studies(sources);
const studyOf = key => distinct.find(study => study.aliases.includes(key));
const findings = [
  ...sources.flatMap(problems),
  ...duplicates(sources.map(s => s.key)).map(k => `${k}: duplicate key`),
  ...hypotheses.flatMap(hypothesisProblems(sources.map(s => s.key))),
];
const isMissing = ({ path }) => !existsSync(path);
const missing = [
  ...distinct.map(source => ({ path: `research/evidence/${fileName(source)}`, render: () => evidenceRecord(agentOf)(source) })),
  ...hypotheses.map(h => ({ path: `research/hypotheses/${hypothesisFile(h)}`, render: () => hypothesisRecord(studyOf)(h) })),
].filter(isMissing);
const pages = [
  { path: `${root}/evidence-register.md`, text: registerPage(sources, titles) },
  { path: `${root}/hypotheses.md`, text: hypothesesPage(studyOf)(hypotheses) },
];
const stale = pages.filter(({ path, text }) => !existsSync(path) || readFileSync(path, 'utf8') !== text);
const check = process.argv.includes('--check');

if (findings.length > 0 || (check && missing.length + stale.length > 0)) {
  console.error([...findings, ...missing.map(m => `missing ${m.path}`), ...stale.map(p => `stale ${p.path}`)].join('\n'));
  process.exitCode = 1;
} else if (!check) {
  missing.forEach(({ path, render }) => writeFileSync(path, render()));
  pages.forEach(({ path, text }) => writeFileSync(path, text));
  console.log(missing.map(({ path }) => path).join('\n'));
}
