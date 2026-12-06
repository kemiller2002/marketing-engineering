# Distribution asset taxonomy

Status: framework (inference), 2026-12-06. Ratings are our qualitative judgments informed by
the cited evidence; they are not measurements.

A **distribution asset** is a durable capacity to put a message in front of a relevant
person at below-market marginal cost. It is an asset only if it (a) persists across periods,
(b) is at least partly controlled by the organization, and (c) can be valued separately from
any single campaign.

## Control axis

| Class | Who controls access | Exit option if the gatekeeper changes terms |
|---|---|---|
| **Owned-permissioned** | Organization holds a contact plus consent | Move to another provider; contacts follow |
| **Owned-gatekept** | Organization holds contact; delivery gatekept (mailbox providers, carriers, app stores) | Partial; must meet gatekeeper rules (EV-DE-006) |
| **Platform-controlled** | Platform holds the graph and ranks distribution | Little; followers rarely portable (EV-DE-008) |
| **Relationship-mediated** | Third parties (partners, creators, affiliates, press) control the audience | Depends on contract and relationship durability |
| **Product-embedded** | Distribution is a property of the product (invites, sharing, integrations) | Survives as long as the product does |

## Asset types

| # | Asset | Class | Portability | Main hazard | Evidence / note |
|---|---|---|---|---|---|
| 1 | Email list (newsletter, customer list) | Owned-gatekept | High | Decay; deliverability; fatigue | EV-DE-003..006, EV-DE-015 |
| 2 | SMS / messaging opt-ins | Owned-gatekept | Medium-high | Strict consent regimes; carrier filtering | Not researched this pass |
| 3 | Paid newsletter subscribers | Owned-gatekept | High (on platforms with export) | Churn; low free-to-paid conversion | EV-DE-014 (low) |
| 4 | Social followers (pages, accounts) | Platform-controlled | Very low | Algorithm changes, bans, regulation | EV-DE-007, EV-DE-008, EV-DE-009 |
| 5 | Search visibility (SEO content library) | Platform-controlled | Content portable, rankings not | Ranking changes; AI summaries / zero-click | EV-DE-001, EV-DE-002 |
| 6 | Professional-network presence (individual profiles) | Platform-controlled, person-bound | Low; leaves with the person | Key-person risk | Not researched |
| 7 | Community (forum, Discord/Slack, events community) | Mixed | Medium (members, not the venue) | Moderation cost; platform venue risk | Not researched |
| 8 | Partner networks (channel, integration, co-marketing) | Relationship-mediated | Contractual | Partner priorities change | Not researched |
| 9 | Referral network (customer advocacy) | Product-embedded / relationship | High within product | Program abuse; reward economics | EV-DE-013, EV-DE-017 |
| 10 | Creator network (sponsorships, equity deals) | Relationship-mediated | Low-medium | Creator churn; disclosure/regulatory | EV-DE-012 |
| 11 | Affiliate relationships | Relationship-mediated | Contractual | Attribution disputes; regulator scrutiny | Not researched |
| 12 | Research publication (reports, datasets, papers) | Owned content, earned reach | High | Relevance decay; citation dependence | See HY-ME-2026-016 (other workstream) |
| 13 | Events / conferences (owned or speaking) | Mixed | Attendee lists portable if consented | High cost per contact; seasonality | Not researched |
| 14 | Developer ecosystem (SDKs, open-source, integrations) | Product-embedded | High | Fork/competitor capture; maintenance | Not researched |
| 15 | Product-led virality (invites, shared artifacts) | Product-embedded | Tied to product | Saturation; spam perception | EV-DE-017 (low) |
| 16 | Earned media relationships | Relationship-mediated | Person-bound | Journalist turnover; news-cycle luck | Not researched |
| 17 | Platform audience on a regulated/at-risk platform | Platform-controlled | Very low | Legal removal | EV-DE-009 |

## Reading the taxonomy

- **Portability** is the share of value recoverable when the gatekeeper changes terms; it is
  the main differentiator between classes and enters the valuation model as `p`.
- **Platform hazard** is the per-period probability of an adverse change; it is highest and
  least diversifiable for platform-controlled assets.
- Owned-gatekept assets are not hazard-free: mailbox-provider rules convert sender behaviour
  (spam complaints, unsubscribe friction) into deliverability loss (EV-DE-006).
- Relationship-mediated and person-bound assets often fail **transferability** between
  products and between people; record who holds the relationship.
