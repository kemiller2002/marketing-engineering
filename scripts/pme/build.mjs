// Effects at the edge: reads sources/*.json, writes missing evidence records and the readable register.
// Existing evidence records are never rewritten, because Praxis provenance lives inside them.
// Usage: node scripts/pme/build.mjs [--check]
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { duplicates, evidenceRecord, fileName, problems, registerPage, studies } from './registry.mjs';

const root = 'research/professional-marketing-engineering';
const { titles, agents } = JSON.parse(readFileSync('scripts/pme/streams.json', 'utf8'));
const agentOf = key => agents[key.split('-')[0]];
const sources = readdirSync(`${root}/sources`).filter(name => name.endsWith('.json')).sort()
  .flatMap(name => JSON.parse(readFileSync(`${root}/sources/${name}`, 'utf8')));
const findings = [...sources.flatMap(problems), ...duplicates(sources.map(s => s.key)).map(k => `${k}: duplicate key`)];
const missing = studies(sources).map(source => ({ path: `research/evidence/${fileName(source)}`, source })).filter(({ path }) => !existsSync(path));
const page = registerPage(sources, titles);
const pagePath = `${root}/evidence-register.md`;
const stale = !existsSync(pagePath) || readFileSync(pagePath, 'utf8') !== page;

if (findings.length > 0 || (process.argv.includes('--check') && (missing.length > 0 || stale))) {
  console.error([...findings, ...missing.map(m => `missing ${m.path}`), ...(stale ? ['register is stale'] : [])].join('\n'));
  process.exitCode = 1;
} else if (!process.argv.includes('--check')) {
  missing.forEach(({ path, source }) => writeFileSync(path, evidenceRecord(agentOf)(source)));
  writeFileSync(pagePath, page);
  console.log(missing.map(({ path }) => path).join('\n'));
}
