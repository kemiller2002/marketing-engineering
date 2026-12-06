# Adversarial review (AR)

Status: completed first pass, 2026-12-06. Research question: RQ-AR-01 ("What evidence
would falsify the foundational hypotheses?"). This workstream tries to break the
program's premises; it does not seek consensus with other workstreams.

## Files

- [adversarial-claims.md](adversarial-claims.md) — eleven adversarial claims (A1–A11)
  with evidence and strength ratings, including an overlap map against existing
  disciplines.
- [hypothesis-falsification.md](hypothesis-falsification.md) — for each of the 16
  foundational hypotheses: falsifiers, existing evidence, adversarial verdict, proposed
  sharper wording.
- [unresolved-disagreements.md](unresolved-disagreements.md) — disagreements preserved for
  synthesis.
- Records: `data/sources/ar.yaml` (SRC-AR-001…026), `data/evidence/ar.yaml`
  (EV-AR-001…026).

## Method and limits

- One-session web search plus fetches of abstract pages. Most academic sources are
  `verified-secondary` (abstract/press-summary level); full texts were not read. Effect
  sizes quoted are those in abstracts or summaries.
- No new data were collected; no experiments were run; nothing here is validation in an
  Echelon setting.
- Searches favoured high-quality causal evidence (field experiments, meta-analyses) over
  vendor data. Where only vendor data exist (CAC trends, posting frequency) the claim is
  rated weak.

## Headline findings

1. **Measurement economics is the strongest threat** (EV-AR-007, EV-AR-001, EV-AR-009):
   ad effects are small and noisy; observational attribution is often wrong; precise
   measurement needs scale small organisations lack. "Measure incremental outcomes" is a
   principle that may be unaffordable at the program's intended scale.
2. **Item-level outcomes are intrinsically hard to predict** (EV-AR-005, EV-AR-006,
   EV-AR-011). HY-ME-2026-001's "more predictable commercial outcomes" should be replaced
   by a claim about decision quality / cost of learning at portfolio level.
3. **BrainCandy is a survivorship-biased case of a pre-built asset** (EV-AR-023). It
   supports HY-ME-2026-011 directionally but cannot inform reproducibility from zero.
4. **AI content: the unconditional trust penalty is contradicted in live data**
   (EV-AR-013); disclosure penalties and homogenisation (EV-AR-014, EV-AR-012) remain.
5. **The discipline overlaps heavily with existing fields**, and the name is already in
   use for Lilien & Rangaswamy's decision-model field (EV-AR-020). The program should
   state its claimed delta.
6. **Best pro-program evidence found:** A/B-testing adoption associated with better
   start-up performance (EV-AR-010), and holdout experiments on Meta remain valid despite
   algorithmic delivery (EV-AR-004).

## Recommendations to synthesis (not decisions)

- Adopt numeric, time-bounded rewordings for HY-ME-2026-001, -002, -003, -005, -006,
  -009, -016 (see hypothesis-falsification.md).
- Split HY-ME-2026-012 and HY-ME-2026-015 into separate testable claims.
- Cost the proposed measurement/agent/governance stack before building it (D-04).
- Acknowledge prior use of the term "marketing engineering".
