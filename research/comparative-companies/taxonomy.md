# Taxonomy of marketing and distribution models

## Dimensions

| Dimension | Values |
|---|---|
| A. Audience ownership | **Owned**: email, subscription, customer accounts. **Rented**: platform followers or feeds. **Borrowed**: partners, affiliates or other creators' audiences. **Embedded**: the product's own sharing and referral loop. |
| B. Primary engine | Content-led, product-led, community-led, creator/founder-led, partner-led, developer-led, or paid/brand-led (capital-intensive spectacle or advertising). |
| C. Paid vs earned | Share of growth that comes from paid media vs organic or word of mouth. In practice this is unknown for most cases, and audited S&M ratios are the only hard proxy (EV-CC-005). |
| D. Starting-asset dependence | A pre-existing audience, founder fame or expertise, capital, a timing shock, or network effects. |

## Model rows

Columns A–D refer to the dimensions above.

| Model | Cases (evidence) | A | B | D (dependence) |
|---|---|---|---|---|
| **Embedded referral and freemium** | Dropbox (EV-CC-001), Canva (EV-CC-008), Duolingo (EV-CC-006) | Embedded, then owned accounts | Product-led | Capital to fund free users; the product must be inherently shareable |
| **Free tier for developers and open source** | Cloudflare (EV-CC-003), PostHog (EV-CC-009), Supabase (EV-CC-010), HashiCorp (EV-CC-012), Plausible (EV-CC-025) | Embedded, plus community (not owned) | Developer-led | Venture capital (except Plausible); a technical audience; timing (Supabase) |
| **Inbound content plus sales** | HubSpot (EV-CC-004), 37signals (EV-CC-029), Stripe Press (EV-CC-011) | Mostly owned (blog, email) | Content-led and founder-led | Founder thought leadership; HubSpot still needed a large sales force |
| **Email newsletter with a referral loop** | Morning Brew (EV-CC-014, EV-CC-015) | Owned | Content-led | Low capital; early in the newsletter category |
| **Expertise subscription** | Stratechery (EV-CC-016), The Information (EV-CC-017) | Owned | Founder-led | Founder's prior expertise and credibility |
| **Community and template ecosystem** | Notion (EV-CC-013), Gymshark ambassadors (EV-CC-021), Glossier (EV-CC-038) | Mixed (accounts, plus rented social) | Community-led | Product fit; outcomes not measured |
| **Partner and affiliate** | ConvertKit/Kit (EV-CC-027, EV-CC-028) | Borrowed, then owned accounts | Partner-led | A clearly defined segment that already uses affiliate programmes |
| **Crowdfunding to an owned base** | Sly Flourish (EV-CC-032), Sine Nomine (EV-CC-033), Exploding Kittens (EV-CC-030), Paizo (EV-CC-031) | Owned plus platform (Kickstarter) | Creator- and community-led | A prior audience (Exploding Kittens), a windfall (Paizo) or years of publishing (the small publishers) |
| **Brand as media house** | Red Bull (EV-CC-019), Liquid Death (EV-CC-020) | Rented plus owned media | Paid/brand-led | Large capital |
| **Creator audience turned into a product** | Feastables (EV-CC-022), MrBeast Burger (EV-CC-023), Prime (EV-CC-024) | Rented (YouTube/social), transferred | Creator-led | Very large founder fame. Results diverge on product operations |
| **Platform-feed publisher** | LittleThings (EV-CC-040), Mic (EV-CC-041), BuzzFeed News (EV-CC-042) | Rented | Content-led | Platform policy; it failed when policy changed |
| **Capital-first launch** | Quibi (EV-CC-034), MoviePass (EV-CC-035), Juicero (EV-CC-037), Clubhouse (EV-CC-036) | Little ownership | Paid or novelty | Capital and timing. Did not convert to demand |
| **Creator portfolio and partner network** | BrainCandy (studied by Workstream BC in `research/braincandy-steppa/`; not assessed here) | Owned plus partner accounts (as reported by BC) | Creator-led and partner-led | Pre-existing audience: see Workstream BC |

## Transferable vs circumstance-dependent capabilities

### Plausibly transferable

These mechanisms recur across unrelated domains and their cost is mainly execution (EV-CC-046,
confidence low):

- Referral loops built into a product or newsletter (Dropbox, Morning Brew)
- Free tier or free core product with a paid upgrade (Cloudflare, Canva, Plausible, Sine Nomine)
- Repeatable partner webinars and affiliate programmes aimed at a defined segment (ConvertKit)
- Expertise-led long-form content to an owned list (Plausible, Sly Flourish, Stratechery)
- Running repeated launches into the same owned base (the tabletop publishers)

### Dependent on unusual circumstances

These should not be treated as playbooks (EV-CC-044):

- **Founder or creator fame.** Feastables, Prime, Exploding Kittens. The same fame also produced
  MrBeast Burger, so fame is not sufficient.
- **Timing shocks.** Clubhouse and Quibi (the pandemic), Supabase (AI coding), Paizo (a
  competitor's misstep).
- **Capital.** Red Bull, Liquid Death, Quibi, and the venture-funded free tiers. At scale,
  Dropbox, HubSpot and Cloudflare still spent 28–62% of revenue on S&M.
- **Network effects and platform policy.** These help while the platform's incentives align
  (early Facebook publishers) and become fatal when the incentives shift.

### What looks transferable but is not

**"Organic replaces paid."** None of the audited cases supports it (EV-CC-005). PostHog itself
moved into paid awareness advertising (EV-CC-009).

## Implications for hypotheses (input to synthesis; this file does not edit the records)

| Hypothesis | Assessment from CC | Key evidence |
|---|---|---|
| HY-ME-2026-002: distribution compounds | Supported for distribution built into the product and for owned lists (Dropbox, Canva, Morning Brew referrals, repeat Kickstarters). Qualified because audited S&M stays at 28–62% of revenue, and Gymshark's profit fell as it scaled. There is no direct marginal-cost evidence. | EV-CC-001, EV-CC-002, EV-CC-003, EV-CC-004, EV-CC-005, EV-CC-021, EV-CC-033 |
| HY-ME-2026-005: knowledge transfers | Qualified. The same mechanisms recur across domains, but no case tests predictive transfer. Audience reach transferred across products, but product quality did not (MrBeast Burger). | EV-CC-046, EV-CC-023, EV-CC-027 |
| HY-ME-2026-007: luck, timing and survivorship | Supported, low confidence. Most outliers coincide with unusual starting conditions. | EV-CC-044, EV-CC-034, EV-CC-036, EV-CC-031, EV-CC-010 |
| HY-ME-2026-008: small-organisation advantage | Supported for niche competition only. No small organisation in the set displaced an incumbent at scale. | EV-CC-045, EV-CC-025, EV-CC-032, EV-CC-033, EV-CC-017 |
| HY-ME-2026-012: owned vs rented | Supported, low–medium confidence. Platform-feed publishers collapsed and email lists proved portable. Confounded by business model and era. | EV-CC-043, EV-CC-040, EV-CC-041, EV-CC-042, EV-CC-018, EV-CC-014 |
| HY-ME-2026-014: content diminishing returns | Unresolved. No public company data on per-content returns. | EV-CC-047 |
| HY-ME-2026-013: engagement is not demand | Supported by the failures (an additional link, outside the brief). | EV-CC-035, EV-CC-036, EV-CC-037, EV-CC-039, EV-CC-024 |
