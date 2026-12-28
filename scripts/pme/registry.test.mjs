import test from 'node:test';
import assert from 'node:assert/strict';
import { hypothesesPage, hypothesisFile, hypothesisProblems, hypothesisRecord } from './hypotheses.mjs';
import { merged, nextAction, workIndex } from './work-index.mjs';
import { cappedConfidence, duplicates, evidenceRecord, problems, recordId, registerPage, reportProblems, studies } from './registry.mjs';

const source = { key: 'B1-04', title: 'A "quoted" title', author: 'X', url: 'https://example.org', method: 'survey', findings: 'f', limitations: 'l', kind: 'vendor', verification: 'abstract', confidence: 'low', hypotheses: [{ id: 'PME-H03', direction: 'qualifies' }] };

test('record IDs satisfy the Praxis artifact pattern', () => {
  assert.equal(recordId('B1-04'), 'EV-PME-B1-2026-0004');
  assert.match(recordId('G-12'), /^EV-[A-Z0-9]+(?:-[A-Z0-9]+)*-[0-9]{4}-[0-9]{4}$/);
});
test('incomplete or unknown values are reported', () => {
  assert.deepEqual(problems(source), []);
  assert.deepEqual(problems({ ...source, url: null, verification: 'read' }), ['B1-04: missing url', 'B1-04: bad verification read']);
  assert.deepEqual(duplicates(['a', 'b', 'a']), ['a']);
});
test('records keep unknowns explicit and link hypotheses by direction', () => {
  const record = evidenceRecord(() => 'agent')(source);
  assert.match(record, /qualifies: \[HY-PME-2026-0003\]/);
  assert.match(record, /supports: \[\]/);
  assert.match(record, /Sample size:\*\* Not established/);
});
test('the register counts sources and links to records', () => {
  const page = registerPage([source], { B1: 'Professions' });
  assert.match(page, /\*\*1 distinct sources, cited under 1 keys\.\*\*/);
  assert.match(page, /\.\.\/evidence\/EV-PME-B1-2026-0004--a-quoted-title\.md/);
});
test('report lint finds missing sections, dashes and unknown sources', () => {
  assert.deepEqual(reportProblems(['A-01'], false)('Fine [A-01].'), []);
  assert.deepEqual(reportProblems(['A-01'], false)('Bad \u2014 [A-02].'), ['contains an em dash or spaced en dash', 'unknown source A-02']);
  assert.equal(reportProblems([], true)('# x').length, 11);
});
test('one study found by two streams becomes one record with the best verification', () => {
  const twin = { ...source, key: 'C-01', verification: 'full-text', hypotheses: [{ id: 'PME-H01', direction: 'supports' }] };
  const [study, ...rest] = studies([source, twin]);
  assert.equal(rest.length, 0);
  assert.equal(study.key, 'C-01');
  assert.deepEqual(study.aliases, ['B1-04', 'C-01']);
  assert.equal(study.hypotheses.length, 2);
});

const hypothesis = { n: 3, charter: 'PME-H03', title: 'Relationships help', statement: 's', mechanism: 'm', supports: ['C-01'], contradicts: [], assumptions: ['a'], before: 'High', after: 'moderate', justification: 'j', applies: 'x', unknowns: ['u'], reconsider: 'r', review: '2027-03-31', changed: 'c', next: 'n' };
test('hypotheses cite evidence through the shared study record and keep empty evidence visible', () => {
  const study = { ...source, aliases: ['B1-04', 'C-01'] };
  const record = hypothesisRecord(() => study)(hypothesis);
  assert.match(record, /supporting_evidence: \[EV-PME-B1-2026-0004\]/);
  assert.match(record, /confidence: medium/);
  assert.match(record, /None found in this cycle/);
  assert.equal(hypothesisFile(hypothesis), 'HY-PME-2026-0003--relationships-help.md');
  assert.match(hypothesesPage(() => study)([hypothesis]), /\*\*moderate\*\*/);
});
test('hypothesis problems name missing fields and unknown sources', () => {
  assert.deepEqual(hypothesisProblems(['C-01'])(hypothesis), []);
  assert.deepEqual(hypothesisProblems([])({ ...hypothesis, next: '' }), ['PME-H03: missing next', 'PME-H03: unknown source C-01']);
});
test('partly read sources cannot carry high confidence', () => {
  assert.equal(cappedConfidence({ verification: 'abstract', confidence: 'high' }), 'medium');
  assert.equal(cappedConfidence({ verification: 'full-text', confidence: 'high' }), 'high');
});
test('two keys for one study count once', () => {
  assert.match(hypothesesPage(() => source)([{ ...hypothesis, supports: ['C-01', 'B1-04'] }]), /1 distinct study\)/);
});
test('the work index prefers started state over backlog status and extracts the next action', () => {
  const queue = [{ id: 'WI-1', title: 't', status: 'ready', priority: 'high', description: 'Why. Next action: do it. Done when: done.' }];
  assert.equal(merged(queue, [{ id: 'WI-1', state: 'complete' }])[0].state, 'complete');
  assert.equal(merged(queue, [])[0].state, 'ready');
  assert.equal(nextAction(queue[0].description), 'do it.');
  assert.match(workIndex(merged(queue, []), '2026-12-28'), /\| WI-1 \| high \| t \| do it\. \|/);
});
