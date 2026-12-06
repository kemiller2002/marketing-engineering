# Continuation instructions for subsequent agents

Read first: `AGENTS.md` (integrity, public boundary, authority), `methodology/record-conventions.md`,
`reports/synthesis.md`, `registers/progress-ledger.md`, `decisions/owner-decision-register.md`.

## State as of 2026-12-06

- 12 workstreams completed a first desk-research pass (A–L). Each has a README stating
  method, gaps and limits.
- 16 foundational hypotheses carry synthesis assessments and adopted operational
  wordings; **none has `validation` other than `none`.**
- 12 experiment protocols (`experiments/EX-ME-2026-001` … `-012`) are `proposed` and need
  owner authorization (ODR-02, ODR-04) before any spend, publication or contact.
- Registers are generated: run `python3 tools/sync_hypotheses.py && python3 tools/validate.py`.

## Rules for continuing

1. Never edit generated registers by hand. Edit YAML / hypothesis files, then regenerate.
2. New sources/evidence for an existing workstream: append to its YAML with the next free
   ID. New workstream: request a new two-letter code in `methodology/record-conventions.md`.
3. Hypothesis status changes require citing new evidence IDs in the record's Assessment
   section and a ledger entry. `validation: experimental` only after an authorized
   experiment completes with a decision record.
4. Model outputs may `qualify`, never `support`, a hypothesis (validator-enforced).
5. Sources marked `partially-verified` or `unverified-recall` are the highest-value
   re-verification targets; upgrading them is useful work that needs no authorization.
6. Append to `registers/progress-ledger.md` at the end of every session.
7. Do not run parallel agents on the same files; assign disjoint directories and ID ranges.

## Highest-value next research (no authorization needed)

1. Re-verify `partially-verified` sources in BC, CC and DE (full texts instead of search
   summaries); especially journalism figures and email-decay benchmarks.
2. Retrieve unverified-recall items: Ehrenberg-Bass/IPA effectiveness data, EU DSA Art. 25
   and UCPD official texts, Schmidt & Eisend 2015, Morwitz 2007.
3. Close comparative gaps: failure base rates (newsletters, Kickstarter, bootstrapped SaaS);
   a professional-services firm with public numbers; Duolingo investor letters.
4. Find any study measuring human review time per AI-drafted marketing item (decides
   HY-ME-2026-004).
5. Find studies of returns to content production volume (HY-ME-2026-014).
6. Read Clarity once access is granted (ODR-09) and finalize REQ-ME-CLARITY.
7. Pre-register analysis plans for the first authorized experiments.

## When experiments are authorized

Follow the protocol file exactly; record deviations; write results as evidence records
with `kind: observation`; write a decision record (`DEC-ME-2026-NNN`) applying
`research/causal-measurement/decision-criteria.md`; update hypothesis status and set
`validation: experimental` only where the protocol's falsification test was run.
