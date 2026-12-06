# Sharing decision rules

Status: framework (inference), 2026-12-06. Decision rules for a federated portfolio
(see [operating-model.md](operating-model.md)). Not legal or tax advice.

## Default positions

| Layer | Default | Rationale |
|---|---|---|
| Methods, research, measurement | **Share** | Non-rival, no consent issue; correlated-failure risk managed with unit QA (EV-PM-008) |
| Infrastructure (martech, data platform) | **Share, logically separated** | Fixed-cost economies; per-entity tenancy keeps consent scope intact (EV-PM-005, EV-PM-006) |
| Knowledge (playbooks, negative results) | **Share** | Transfer is the point; label context of origin |
| Relationships (creators, partners, press) | **Register centrally, own locally** | Relationships are person- and brand-bound |
| Audiences (contacts, followers) | **Do not share by default** | Consent scope, fatigue externality, incompatibility |
| Identity (brand, voice, endorsement) | **Do not share by default** | Reputation contagion (EV-PM-003, EV-PM-004) |

## Audience-sharing test (all must pass)

1. **Consent scope**: the original permission covers the new use, or fresh opt-in is
   collected. Intra-group legitimate interest under GDPR is limited to internal administrative
   purposes (EV-PM-005); assume marketing a sibling's product requires its own basis.
2. **Relevance**: estimated share of the source audience in the target's buyer profile is high
   enough that `f_j = relevance x consent_scope` justifies the fatigue cost (valuation
   framework, transfer section).
3. **Fatigue budget**: the added sends fit under the source asset's commercial-intensity cap;
   the target pays a transfer price (operating-model section 3).
4. **Trust symmetry**: a failure in the target would not damage the source's core trust
   (dominant-to-weaker spillover is stronger, EV-PM-003).
5. **Disclosure**: sibling promotion is disclosed as such ("from our sister company"), since
   readers often fail to recognize sponsored material (EV-DE-012).
6. **Measurability**: a holdout can estimate incremental effect on both units.

If any fails: share via **opt-in bridge** (invite the audience to join the sibling's own list)
rather than direct use.

## Identity-sharing test

Share a master brand or endorsement only if buyers overlap, the endorsement adds credibility
the unit lacks, reputational risk is symmetric and low, and regulatory regimes are compatible.
Note that common branding plus data sharing can expand privacy-law scope (EV-PM-006).

## Conflicts of interest

- Research or reviews published by one unit must not favour a sibling without disclosure.
- Advisory units (A) must not use client-derived insight for siblings' marketing.
- Measurement is run by the centre, not by the unit whose results are judged.

## Cross-product attribution

Attribute with holdouts at the audience level (randomize who receives cross-promotion), not
with last-click; record fatigue cost on the source unit. Share priors (decay, fatigue) across
units only with the context of origin attached.

## Hypothetical worked cases

| Proposal | Decision |
|---|---|
| Use the open-source tool's users (C) to recruit for the advisory firm's (A) research panel | Opt-in bridge; developer users consented to tool updates, not advisory marketing |
| Promote the consumer game (B) to the advisory list (A) | Reject; relevance and trust symmetry fail |
| Share the experimentation registry and holdout tooling across A, B, C | Share |
| Run all three units' content through one AI-assisted pipeline | Share pipeline; unit-level editorial sign-off and disclosure (EV-PM-008) |
| Endorse C as "by A" | Only after testing; developer trust may not transfer to advisory buyers or vice versa |
