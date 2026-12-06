# Governance controls for AI-native marketing

Design principle: **agents may think, draft and recommend. Only accountable humans may act externally.**
Each control lists its evidential or regulatory basis. Where a control is a design choice
without direct evidence, it says so.

## 1. Hard prohibitions on autonomous action (non-negotiable)

Agents must not, without a recorded human approval:

| Prohibited autonomous action | Basis |
|---|---|
| Publish to any public channel (social, web, email, PR) | Liability for system outputs (EV-AI-023). Platform AI-labeling obligations (EV-AI-019). Backlash risk (EV-AI-024) |
| Create, change or increase paid promotion or any spend | Financial authority; the repository authority boundary (AGENTS.md §3) |
| Contact creators, customers, journalists or partners | Relationship trust is part of the human core (HY-ME-2026-006). Endorsement rules apply |
| Make contractual, pricing or offer commitments | Liability (EV-AI-023) |
| Generate, solicit or post reviews or testimonials | AI-generated fake reviews are unlawful under the FTC rule (EV-AI-016). The Rytr action shows tool providers are also exposed (EV-AI-017). **Agents never write reviews or testimonials, not even as drafts presented as customer voice** |
| Create or operate accounts, buy followers or engagement | FTC rule on fake social indicators (EV-AI-016). TikTok deceptive-behavior rules (SRC-AI-018) |

Implementation: agents hold **no credentials** for publishing, ad accounts or payment systems.
They write to a queue. Only a human-controlled release step holds the credentials. This
separation is a design choice, not something a cited study tested.

## 2. Approval gates

| Gate | Trigger | Approver | Required inputs |
|---|---|---|---|
| G1 Brief approval | New campaign or content line | Strategy owner | Objective, audience, claims allowed, budget cap, disclosure plan |
| G2 Claim substantiation | Any factual, comparative, health, financial or performance claim | Claim owner (human), with the verifier agent's report attached | Source for every claim, verified against the source text |
| G3 Creative and brand-safety review | Every public asset, or every template plus sampled instances | Creative or brand owner | Critic report, compliance report, AI-use record |
| G4 Release | Publication or scheduling | Named releaser (may be the same person as G3 in a small organization) | G2 and G3 passed; disclosure label set |
| G5 Spend | Any paid activation or budget change | Budget owner | Cap, kill criteria, measurement plan |
| G6 External contact | Creator, partner or press outreach | Relationship owner | Message, terms, disclosure obligations |

**Bounded pre-approval** is allowed only for templated, low-risk, reversible items. For example, a set of
pre-approved post variants with no new claims may be scheduled within a fixed window and cap. A
human must still approve the template, and the system enforces the bounds.

## 3. Audit trail

Log every artifact with:
- the producing agent role, model and version, prompt and template identifier, and input source IDs
- the verifier and critic outputs, and the human decision with name, time and rationale
- the AI-use classification (none, assistive edit, generated) for disclosure
- the publication record and any later corrections or takedowns

Purpose: to show editorial responsibility (EV-AI-018), to support platform disclosure (EV-AI-019),
to allow incident review, and to measure the critical unknown: human review time per artifact
(see [operating-models-comparison.md](operating-models-comparison.md), A7).

## 4. Disclosure policy

- **Label realistic synthetic media** (people, events, places, voices) wherever platforms
  require it. YouTube and TikTok require such labels. Meta now limits recommendation of unlabeled
  realistic AI content (EV-AI-019). In the EU, deep fakes must be disclosed under Art. 50(4) (EV-AI-018).
- **Never present AI output as a real person's experience** (reviews, testimonials, UGC-style
  "customer" voices). See EV-AI-016.
- **Disclosure wording.** The evidence says labels can reduce perceived accuracy because viewers assume full automation
  (EV-AI-010). Evidence on whether disclosure helps or hurts trust is mixed (EV-AI-012, EV-AI-013). Wording
  that accurately conveys human oversight is a hypothesis to test. Do not test it by withholding disclosure that is required.
- **Do not engineer away the "AI look" in order to avoid required disclosure.** EV-AI-007 shows that the AI look costs CTR.
  The lawful response is better creative plus correct labels, not concealment.

## 5. Claim-substantiation checks

- Every claim in an outgoing asset maps to a source record. The verifier agent re-reads the source
  and checks that it supports the claim as worded. A human signs off on G2.
- Classes that always need human sign-off: health, safety, financial outcomes, environmental
  claims, comparisons with named competitors, statistics and quotations.
- Basis: residual hallucination even when grounded (EV-AI-015). The FTC has acted against unsupported AI-capability claims
  (DoNotPay, EV-AI-017). The firm is liable for its system's statements (EV-AI-023).

## 6. Brand-safety and creative-diversity review

- The critic agent screens for brand rules, sensitive topics, likeness and IP risks, and the "AI look".
  A human makes the final call.
- **Diversity controls** against homogenization (EV-AI-005, EV-AI-006): require a share of
  human-seeded concepts in every ideation batch, measure similarity between outputs, and retire
  over-used patterns. These are design choices. Their thresholds are untested.

## 7. Kill switches and incident response

- **Global pause.** One human action halts all queues and scheduled posts and revokes agents' tool access.
- **Per-campaign stop criteria** are set at G5, for example spend cap, negative-sentiment spike or platform warning.
- **Takedown runbook.** Remove the asset, log the incident, notify the owner, and correct the public record if a claim was wrong.
  McDonald's Netherlands removed its ad about three days after launch (EV-AI-024). A small organization should aim to act in hours.
- **Model change control.** Treat a model or version upgrade as a change that needs re-validation of
  verifier accuracy, because the capability frontier moves (EV-AI-004).

## 8. Knowledge-base hygiene

- Tag provenance on every record: observed, source-reported, inferred or generated.
- Agents may not cite agent-generated content as evidence (EV-AI-025, by analogy to EV-AI-014).
- Periodically inject fresh first-hand data, such as interviews and experiment results.

## 9. Governance burden: who carries it

In a small organization, gates G1–G6 fall on one to two people. **This is the binding constraint on the
AI-native model's cost advantage** (EV-AI-022). Batch approvals into a daily review session.
Use bounded pre-approval for low-risk templates. Never remove G2, G4, G5 or G6.
