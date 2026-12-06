# Portfolio marketing (Workstream H, code `PM`)

Status: first research pass, 2026-12-06. Primary questions: RQ-09 and RQ-PM-01. Research,
not authorization. All portfolio examples are **hypothetical** (public repository rule).

## Files

| File | Contents |
|---|---|
| [operating-model.md](operating-model.md) | Centralized vs decentralized vs federated comparison; recommended federated model; cost allocation |
| [sharing-decision-rules.md](sharing-decision-rules.md) | Rules for what to share (methods, infrastructure, audiences, identity) and when |
| `data/sources/pm.yaml`, `data/evidence/pm.yaml` | SRC-PM-001..009, EV-PM-001..010 |

## Findings in brief

1. **Brand architecture affects firm outcomes, but direction is contingent.** In large US
   firms corporate branding is associated with higher Tobin's q than house-of-brands
   (EV-PM-001, low confidence, contradicts a strong reading of HY-ME-2026-009); portfolio scope,
   segment count and intra-portfolio competition all matter (EV-PM-002).
2. **Linked identities share reputational shocks.** Negative chatter spills over within a brand
   family and across brands (EV-PM-003); spillover strength depends on how strongly and in
   which direction brands are associated (EV-PM-004) - so linkage is a design choice.
3. **Sharing audiences is legally costlier than sharing methods.** GDPR's intra-group
   legitimate interest is limited to internal administrative purposes (EV-PM-005); under CCPA
   common branding plus data sharing pulls affiliates into scope (EV-PM-006).
4. **Shared services can be cost-allocated with established methods** (pooled costs,
   allocation keys, cost-plus for low value-adding services) (EV-PM-007).
5. **Shared methods carry correlated-failure risk**: a parent-built content model was used
   across sister sites before errors forced a pause (EV-PM-008).
6. Media holding companies have kept acquired newsletter brands separate (EV-PM-009, low).

## Recommendation

A **federated model**: centralize research, measurement, experimentation methods, martech,
data infrastructure and knowledge; keep audience relationships, editorial voice and brand
identity with each business unless an explicit sharing test is passed. See EV-PM-010 and
[operating-model.md](operating-model.md).

HY-ME-2026-009: **partially supported, contingent** (low confidence). The "centralize methods"
half is supported by legal/cost logic but has no direct comparative test; the "centralizing
audiences/identity destroys advantage" half holds where audiences are incompatible or
reputational risk is asymmetric, and is contradicted for large firms with coherent portfolios
(EV-PM-001).

## Gaps

No direct comparative study of centralized/federated/decentralized marketing organizations
in small multi-business portfolios; marketing centre-of-excellence outcome data; Red Ventures,
Dotdash Meredith and venture-studio operating details (not retrieved this pass); P&G brand
management history (not retrieved); ePrivacy consent requirements for cross-entity email.
