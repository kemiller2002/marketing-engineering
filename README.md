# Marketing Engineering

A research program for evidence-driven, repeatable marketing, audience development and distribution across the entire Echelon portfolio and applicable to other organizations.

**Status (2026-12-06):** first research pass complete across 12 workstreams. 416 sources, 367 evidence records, 16 hypotheses with assessments, 12 experiment protocols. **No experiment has been run; Marketing Engineering is not a validated discipline.** Research is not authorization to publish campaigns, spend money, contract with creators or build software.

## Start here

- [Comprehensive synthesis](reports/synthesis.md): answers to the 14 synthesis questions
- [Roadmap](reports/roadmap.md) · [Limitations and open questions](reports/limitations-and-open-questions.md)
- [Owner decision register](decisions/owner-decision-register.md)
- [Theoretical foundations](methodology/theoretical-foundations.md) · [Operating method](methodology/operating-method.md) · [Risk and ethics governance](methodology/risk-and-ethics-governance.md) · [Knowledge specification](methodology/knowledge-specification.md)
- Registers (generated): [hypotheses](registers/hypothesis-register.md), [evidence](registers/evidence-register.md), [sources](registers/source-register.md), [experiments](registers/experiment-register.md), [research questions](registers/research-questions.md), [progress ledger](registers/progress-ledger.md)
- [BrainCandy and Steppa case study](research/braincandy-steppa/README.md)
- [Research agenda and workstreams](research/README.md)
- For agents: [AGENTS.md](AGENTS.md), [continuation instructions](agents/CONTINUATION.md)

## Mission

Investigate marketing as an engineered organizational capability, rather than a series of isolated promotional campaigns. Develop reusable methods for discovering audiences, building trust, producing useful content, testing hypotheses, developing distribution relationships, measuring incremental commercial outcomes and accumulating knowledge across products and services.

Scope includes business-to-business, business-to-consumer, professional services, research, open-source projects and regulated markets. No single product or channel defines the discipline.

## Research principles

- Separate verified observations, source-reported claims, hypotheses, experiments and conclusions.
- Measure incremental outcomes and economics, not just followers, impressions or downloads.
- Compare approaches across audience types and organizational maturity; test starting from zero rather than assuming existing distribution.
- Preserve sources, provenance, reproducibility, negative results, uncertainty and decision rationale.
- Investigate AI-assisted and human workflows against equivalent cost and quality baselines.
- Respect privacy, intellectual property, platform rules, sponsorship disclosure and human accountability. No deceptive engagement or spam.
- Keep confidential business plans, internal customer data, budgets and unpublished company decisions out of this public repository.

## Repository layout

| Path | Contents |
|---|---|
| `research/<workstream>/` | Workstream reports (A–L) |
| `methodology/` | Foundations, operating method, governance, record conventions, knowledge spec |
| `experiments/` | Experiment protocols (`EX-ME-2026-NNN`) |
| `models/` | Reproducible functional Python models (economics, Steppa scenarios, distribution valuation, measurement) |
| `data/` | Source, evidence and artifact registers (YAML) |
| `registers/` | Hypotheses (canonical) and generated registers |
| `decisions/` | Decision records and owner decision register |
| `requirements/` | Proposed cross-repository requirements (not implemented) |
| `schemas/` | JSON Schemas for structured records |
| `reports/` | Synthesis, roadmap, limitations |
| `tools/` | `validate.py`, `sync_hypotheses.py` |

## Reproduce

```bash
python3 tools/sync_hypotheses.py && python3 tools/validate.py   # registers + integrity
python3 models/economics/run.py                                 # economics (seeded)
python3 models/steppa/scenario.py                               # Steppa scenarios
python3 models/distribution/valuation.py                        # distribution valuation example
```

Requires Python 3 with `numpy` and `pyyaml`.
