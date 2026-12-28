// Pure functions that project PME source registers into Praxis evidence records and a readable register.
export const recordId = key => {
  const [stream, n] = key.split('-');
  return `EV-PME-${stream.toUpperCase()}-2026-${n.padStart(4, '0')}`;
};

const slug = title => title.toLowerCase().normalize('NFKD').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').split('-').slice(0, 8).join('-');
export const fileName = source => `${recordId(source.key)}--${slug(source.title)}.md`;

const required = ['key', 'title', 'url', 'method', 'findings', 'limitations', 'kind', 'verification', 'confidence'];
const verifications = ['full-text', 'abstract', 'secondary', 'search-snippet'];
const confidences = ['high', 'medium', 'low'];
const kinds = ['peer-reviewed', 'working-paper', 'official-statistics', 'legal-text', 'independent-industry', 'vendor', 'practitioner', 'product-page', 'echelon-internal'];

export const problems = source => [
  ...required.filter(field => !source[field] && !(field === 'url' && source.kind === 'echelon-internal')).map(field => `${source.key}: missing ${field}`),
  ...(verifications.includes(source.verification) ? [] : [`${source.key}: bad verification ${source.verification}`]),
  ...(confidences.includes(source.confidence) ? [] : [`${source.key}: bad confidence ${source.confidence}`]),
  ...(kinds.includes(source.kind) ? [] : [`${source.key}: bad kind ${source.kind}`]),
];

export const duplicates = keys => keys.filter((key, index) => keys.indexOf(key) !== index);

// Several streams found the same study independently. One study gets one evidence record, so it is never counted twice.
const studyId = title => title.toLowerCase().replace(/[^a-z0-9 ]/g, '').split(/\s+/).slice(0, 6).join(' ');
const bestFirst = (a, b) => verifications.indexOf(a.verification) - verifications.indexOf(b.verification);
const distinctLinks = links => [...new Map(links.map(link => [`${link.id}/${link.direction}`, link])).values()];

// Abstracts hide attrition, subgroup and robustness problems, so nothing read only in part is recorded as high confidence.
export const cappedConfidence = source => source.verification !== 'full-text' && source.confidence === 'high' ? 'medium' : source.confidence;

export const studies = sources => Object.values(Object.groupBy(sources, source => studyId(source.title)))
  .map(group => ({
    ...group.toSorted(bestFirst)[0],
    aliases: group.map(source => source.key),
    hypotheses: distinctLinks(group.flatMap(source => source.hypotheses ?? [])),
  }));

const text = value => (value ?? '').toString().replace(/\s+/g, ' ').trim();
const yaml = value => JSON.stringify(text(value));
const known = value => text(value) || 'Not established from the material retrieved.';
const hypothesisId = id => id.replace(/^PME-H(\d+)$/, (_, n) => `HY-PME-2026-${n.padStart(4, '0')}`);
const hypothesisIds = (source, directions) => (source.hypotheses ?? [])
  .filter(h => /^PME-H\d+$/.test(h.id) && directions.includes(h.direction))
  .map(h => hypothesisId(h.id));
const inline = ids => `[${ids.join(', ')}]`;

const verificationNote = {
  'full-text': 'The agent opened the source itself.',
  abstract: 'The agent read the abstract or bibliographic record only, not the full paper.',
  secondary: 'The agent saw this source only as described by another source.',
  'search-snippet': 'The agent saw only a search result excerpt. Treat as a lead until opened.',
};

export const evidenceRecord = agentOf => source => `---
id: ${recordId(source.key)}
title: ${yaml(source.title)}
research_area: professional-marketing-engineering
evidence_type: ${source.verification === 'secondary' || source.verification === 'search-snippet' ? 'secondary' : 'primary'}
source_title: ${yaml(source.title)}
source_author: ${yaml(source.author)}
source_publisher: ${yaml(source.publisher)}
source_uri: ${yaml(source.url)}
source_date: ${yaml(source.published)}
retrieved: ${source.accessed ?? '2026-12-28'}
created_by_agent: ${agentOf(source.key)}
source_kind: ${source.kind}
verification: ${source.verification}
confidence: ${cappedConfidence(source)}
supports: ${inline(hypothesisIds(source, ['supports']))}
contradicts: ${inline(hypothesisIds(source, ['contradicts']))}
qualifies: ${inline(hypothesisIds(source, ['qualifies']))}
related_theories: []
tags: [pme, stream-${source.key.split('-')[0].toLowerCase()}]
---

# ${text(source.title)}

Report citation keys: ${(source.aliases ?? [source.key]).join(', ')}

## Evidence summary

${known(source.findings)}

## Source provenance

- **Method:** ${known(source.method)}
- **Population:** ${known(source.population)}
- **Sample size:** ${known(source.sample)}
- **Verification:** ${source.verification}. ${verificationNote[source.verification]}

## Limitations

${known(source.limitations)}

## Potential biases

${known(source.bias)}
`;

const cell = value => text(value).replace(/\|/g, '\\|');
const row = recordOf => source => `| ${source.key} | [${cell(source.title)}](../evidence/${fileName(recordOf(source))}) | ${cell(source.author)} | ${cell(source.published)} | ${source.kind} | ${cell(source.method)} | ${source.verification} | ${cappedConfidence(source)} |`;
const tally = (sources, field, values) => values
  .map(value => [value, sources.filter(source => source[field] === value).length])
  .filter(([, n]) => n > 0)
  .map(([value, n]) => `| ${value} | ${n} |`)
  .join('\n');

export const registerPage = (sources, streamTitles) => {
  const distinct = studies(sources);
  const byKey = new Map(distinct.flatMap(study => study.aliases.map(key => [key, study])));
  const shared = distinct.filter(study => study.aliases.length > 1);
  return `# Research evidence register

Generated by \`node scripts/pme/build.mjs\` from [the stream source registers](sources/). Do not edit by hand. Each row links to its canonical Praxis evidence record, which holds the population, sample, findings, limitations and biases. Charter evidence PME-E01 to PME-E11 stays in [the charter](README.md).

**${distinct.length} distinct sources, cited under ${sources.length} keys.** Verification says how much of the source the research agent actually saw. Anything marked \`secondary\` or \`search-snippet\` is a lead, not settled evidence. Confidence is capped at medium for anything not read in full.

| Verification | Count |
|---|---|
${tally(distinct, 'verification', verifications)}

| Source kind | Count |
|---|---|
${tally(distinct, 'kind', kinds)}
${Object.entries(streamTitles).map(([stream, title]) => [title, sources.filter(source => source.key.split('-')[0] === stream)])
  .filter(([, rows]) => rows.length > 0)
  .map(([title, rows]) => `
## ${title}

| Key | Source and record | Author | Date | Kind | Method | Verification | Confidence |
|---|---|---|---|---|---|---|---|
${rows.map(row(source => byKey.get(source.key))).join('\n')}
`).join('')}
## Same study, several keys

Different agents found these independently. Count each line once.

| Keys | Study |
|---|---|
${shared.map(study => `| ${study.aliases.join(', ')} | ${cell(study.title)} |`).join('\n')}
`;
};

const sections = ['Executive summary', 'Important findings', 'Practical implications', 'Supporting evidence', 'Contradictory evidence', 'Examples', 'Limitations', 'Recommendations', 'Outstanding questions', 'Sources', 'Praxis work items'];

export const reportProblems = (keys, needsSections) => markdown => [
  ...(needsSections ? sections.filter(name => !new RegExp(`^## ${name}\\s*$`, 'm').test(markdown)).map(name => `missing section ${name}`) : []),
  ...(/\u2014| \u2013 /.test(markdown) ? ['contains an em dash or spaced en dash'] : []),
  ...[...new Set(markdown.match(/(?<!Table )\b(?:[A-R]|B[12])-\d{2}\b/g) ?? [])].filter(key => !keys.includes(key)).map(key => `unknown source ${key}`),
];
