# Workstream F: AI-native marketing operations

Research question: **RQ-AI-01**, which asks how marketing operations should be designed AI-native and where human participation matters most. It also contributes to RQ-04 and RQ-06.
Status: first pass completed 2026-12-06. Evidence: `data/evidence/ai.yaml` (EV-AI-001 to EV-AI-028). Sources: `data/sources/ai.yaml` (SRC-AI-001 to SRC-AI-026).

This is research, not authorization. Nothing here was run on a live audience. The cost
figures are a scenario (model output), not observed costs.

## Documents

| File | Contents |
|---|---|
| [operating-models-comparison.md](operating-models-comparison.md) | Four operating models compared on 12 criteria, plus an illustrative staffing and cost table with labeled assumptions |
| [human-vs-agent-allocation.md](human-vs-agent-allocation.md) | 13 marketing activities, each classified as human-led, delegable, delegable-with-verification or requires-explicit-approval |
| [governance-controls.md](governance-controls.md) | Approval gates, audit trail, disclosure, claim substantiation, brand safety, kill switches and the regulatory and platform basis for each |
| [agent-role-design.md](agent-role-design.md) | Agent roles (researcher, analyst, drafter, critic/verifier, compliance checker, and others) with explicit authorities and prohibitions |

## Headline findings

1. **Measured advantage exists, at the task level and inside the frontier.** Randomized
   and field studies show large speed and quality gains on writing, support and consulting
   tasks: 40% less time and 18% higher quality in EV-AI-001; +14% overall and +34% for novices
   in EV-AI-002; 12.2% more tasks done 25.1% faster at more than 40% higher quality in EV-AI-003. They also show competitive
   or better click-through rates for AI-generated ad creative (EV-AI-006, EV-AI-007, EV-AI-009). None of these
   studies measures sales, long-run brand outcomes or a whole marketing organization.
2. **The frontier is jagged.** On a task outside the frontier, consultants using AI were
   19 percentage points *less* likely to be correct (EV-AI-004). Even on grounded summarization, hallucination
   rates are roughly 2–24% across about 120 models (EV-AI-015). Verification is therefore
   a structural cost, not an optional one.
3. **Homogenization is the creative risk.** AI raises the quality of individual pieces but narrows
   the variety across pieces (EV-AI-005, EV-AI-006). This is a plausible mechanism for
   diminishing differentiation returns at high volume (EV-AI-027; links to HY-ME-2026-014).
4. **The disclosure and detection penalty is real but conditional.** An "AI-generated" label lowers
   perceived accuracy and sharing (EV-AI-010) and reportedly lowers ad CTR (EV-AI-008).
   AI creative wins on CTR only when it does not "look AI" (EV-AI-007). Some studies find
   that disclosure raises trust or attention (EV-AI-012, EV-AI-013). Platforms now penalize
   *non*-disclosure of realistic AI content, and Meta removes it from recommendations as of 2026-12-02 (EV-AI-019).
5. **Compute cost is small and governance labor is the cost driver.** Under stated assumptions, inference
   costs about $45–$6,500 per month, against $39k–$167k per year of human governance wages (EV-AI-022, model output).
6. **Accountability cannot be delegated.** Firms are liable for what their AI systems say
   (EV-AI-023). AI-generated fake reviews are explicitly unlawful in the US (EV-AI-016, EV-AI-017).
   EU law treats human editorial responsibility as the condition for exempting AI-generated text (EV-AI-018).

## Recommended design (summary)

The recommended design is **Model 3: AI-native with human governance**, applied to research, analysis,
drafting, variant generation and monitoring. It has a hard rule that *no* public publication, paid
spend, outreach to creators or contractual commitment happens without a named human approver.
Humans keep positioning, taste and selection, relationships, out-of-frontier judgment and
accountability. Creator networks (Model 4) are a distribution complement, not an operating
model for the core. Details are in the four documents above.

## Hypothesis assessments (proposed to synthesis; this workstream does not edit hypothesis records)

| Hypothesis | Proposed assessment | Key evidence |
|---|---|---|
| HY-ME-2026-004 (AI-native lower cost at equivalent quality) | **Partially supported at task level; unresolved at organization level.** Cost advantage is likely (model output). Quality parity is supported for in-frontier text and CTR but not tested for conversion or brand. | Supports: EV-AI-001, -002, -003, -006, -009, -022, -028. Qualifies: EV-AI-004, -007, -008, -015, -016, -017, -018, -019, -023 |
| HY-ME-2026-015 (AI content trust/differentiation penalty) | **Supported with qualifications.** The penalty is reliably triggered by labels or a visible "AI look"; there is contrary evidence that disclosure can increase trust. Confidence: low-to-medium. | Supports: EV-AI-005, -007, -008, -010, -011, -024. Contradicts: EV-AI-013. Qualifies: EV-AI-012, -019, -028 |
| HY-ME-2026-014 (content volume diminishing returns) | **Mechanism plausible; not tested.** No volume-response data was retrieved. | EV-AI-027 (supports, inference); qualifies: EV-AI-005, -006, -025 |
| HY-ME-2026-006 (bounded non-standardizable core) | **Consistent with the evidence.** The out-of-frontier failure, homogenization and the legal role of editorial responsibility all point to a human core. | EV-AI-004, -005, -006, -018, -025, -026 |
| HY-ME-2026-008 (small-org advantage) | **Weak support for the mechanism.** AI gains are largest for less experienced workers, but nothing measures market-share outcomes. | EV-AI-002, -003, -026 |

## Gaps

- No retrieved study measures **sales, retention or brand equity** for AI-native rather than
  human marketing organizations. No study covers organization-level operating models at all.
- Founder-time and governance-burden figures are assumptions. Human review time per AI artifact
  is the critical unknown parameter, and the experiment needed is to time it.
- Creator-network costs and outcomes need data from the DE and EC workstreams.
- The current status of EU AI Act Article 50 amendments, paid-ad AI disclosure rules on each platform, and a
  second vendor's API pricing were not retrieved because the search budget ran out on 2026-12-06.
- Hallucination rates for **marketing claims** specifically, such as product specifications, comparative claims and
  health claims, are unknown. EV-AI-015 covers summarization only.
