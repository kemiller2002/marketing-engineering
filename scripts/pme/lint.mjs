// Checks research reports: required sections, no em dashes, and citations that match the source registers.
// Usage: node scripts/pme/lint.mjs
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { reportProblems } from './registry.mjs';

const root = 'research/professional-marketing-engineering';
const keys = readdirSync(`${root}/sources`).filter(name => name.endsWith('.json'))
  .flatMap(name => JSON.parse(readFileSync(`${root}/sources/${name}`, 'utf8')).map(source => source.key));
const files = ['.', 'reports', 'professions', 'deliverables', 'reviews', 'cycle-2', 'cycle-3', 'cycle-4', 'cycle-5', 'cycle-6'].filter(dir => existsSync(`${root}/${dir}`))
  .flatMap(dir => readdirSync(`${root}/${dir}`).filter(name => name.endsWith('.md')).map(name => ({ dir, path: `${root}/${dir}/${name}` })));
const found = files.flatMap(({ dir, path }) =>
  reportProblems(keys, dir === 'reports' || dir === 'professions')(readFileSync(path, 'utf8')).map(problem => `${path}: ${problem}`));
const cited = new Set(files.flatMap(({ path }) => readFileSync(path, 'utf8').match(/(?<!Table )\b(?:[A-R]|B[12])-\d{2}\b/g) ?? []));
console.log([...found, ...keys.filter(key => !cited.has(key)).map(key => `${key}: registered but never cited`)].join('\n') || 'reports clean');
process.exitCode = found.length > 0 ? 1 : 0;
