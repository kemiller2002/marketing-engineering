# Steppa economic reconstruction

Status: preliminary, 2026-12-06. Workstream BC part 2 (RQ-BC-04). Scenario model:
`models/steppa/` (MODEL OUTPUT, NOT EVIDENCE). Every quantity below is labelled
**evidenced**, **derived** (arithmetic on evidenced figures plus stated interpretation),
**third-party estimate**, or **scenario-only**.

## 1. Revenue mechanics (evidenced, from stated rules)

Steppa earns from players, not from the prize pool (current model, EV-BC-204):

- **Service fee per entry**: flat amount plus a percentage of the stake. It was stated as
  $0.50 + 4% in Oct 2026 (SRC-BC-205) and $0.99 + 5% in Dec 2026 (SRC-BC-204). Pro
  subscribers do not pay it.
- **Creator fee**: 5% on public challenges. It passes through to the challenge creator.
- **Rake challenges**: 15% of the pool, 5 points of which go to the creator.
- **Legacy model** (challenges created before 2026-06-18): a 5-15% platform fee taken from
  the pool, falling as the completion rate rises. When nobody finishes, the company keeps
  the remainder (EV-BC-205).
- **Steppa Pro**: App Store in-app purchases from $4.99 to $119.99, for example $119.99 a
  year or $19.99 a month (EV-BC-206).
- **Solo Goal ("Me vs Me")**: missed-day amounts are retained. **Sponsored challenges**:
  sponsor fee of up to 15% on the funded pool (EV-BC-223).
- **Processors**: Whop takes entry payments and handles international payouts; Mercury
  handles ACH; PayPal handles PayPal/Venmo payouts (SRC-BC-208).

## 2. Evidence status by quantity

| Quantity | Status | What exists |
|---|---|---|
| Gross stake flow | evidenced (self-reported) | "$5.4M+ paid out" (EV-BC-207); "Millions in challenge volume, not revenue" (EV-BC-208) |
| Users | evidenced (self-reported) | 215k+ players signed up; 250K+ downloads (EV-BC-207, EV-BC-208) |
| App Store rank | partially evidenced | #7 peak (self-reported, no category/date); #154 Top Free H&F on 2026-10-25 (third-party) (EV-BC-208, EV-BC-220) |
| Revenue | third-party estimate, likely partial | ~US$90K for Sep 2026, probably App Store IAP (Pro) only. Entry fees go through Whop and are probably invisible to store trackers (EV-BC-220, EV-BC-221) |
| Take rate | derived | ~4% of headline pool in one observed challenge (EV-BC-212); ~5-9% of stake volume in the scenario model |
| Creator compensation rates | evidenced | $1/1K views, max $600 (Content Rewards); $100/video + 7% of sales (Trybe); per-1K Post Rewards at undisclosed in-app rates; referral and starter credits $0.50-$15 (EV-BC-213, EV-BC-214, EV-BC-215, EV-BC-216) |
| Creator spend | partially evidenced | $489 (Content Rewards, exhausted); $5K+ (Trybe). Post Rewards spend unknown |
| Content production cost | scenario-only | Static memes and faceless slideshows suggest low unit cost. No figures published |
| Distribution cost (BrainCandy network) | scenario-only | Related party. BrainCandy prices campaigns per 1K views, but no Steppa rate or placement count is public |
| Paid ads | unknown | Ad libraries not accessed. A tracker score suggests UGC used in ads (EV-BC-214) |
| CAC, conversion to paid | scenario-only | No funnel data |
| Retention, LTV | scenario-only | No cohort data. Reviews mention both habitual use ("a number of months") and churn triggers (step-count disputes) (EV-BC-222) |
| Contribution margin, profitability | scenario-only | No financials |
| Completion rate | one data point | 88.8% in "Big Spenders" (EV-BC-211) |

## 3. Derived arithmetic

**"Big Spenders" (Aug 2026).** Assumptions: uniform stakes, up-front-fee model, no Pro
waivers (EV-BC-212). The pool was $159,450 from 1,017 entrants, a mean stake of about $157.
Each of the 903 finishers received $176.57, about $20 above stake. At $0.50 + 4%, service
fees total about $6.9K. Under these assumptions Steppa's revenue was about 4% of the
headline "$159K prize pool". This is why "challenge volume" and "paid out" overstate
company economics by more than an order of magnitude.

**Content Rewards.** $489 bought 596.1K approved views, an effective ~$0.82 per 1K views
(EV-BC-213). Installs from those views are unknown.

## 4. Scenario model (model output only)

`models/steppa/scenario.py` uses 20,000 uniform draws (seed 20261206). Anchors and
assumptions are listed in `models/steppa/output.md`. Summary (p5 / p50 / p95):

| Output | p5 | p50 | p95 |
|---|---|---|---|
| Derived average stake | $37 | $47 | $59 |
| Paying users | 15K | 25K | 56K |
| Net revenue to date (fees + Pro net) | $0.62M | $0.89M | $1.18M |
| Contribution, cash basis | -$0.39M | +$0.07M | +$0.49M |
| Imputed BrainCandy placement value | $0.08M | $0.42M | $1.53M |
| Contribution after imputed placement value | -$1.54M | -$0.41M | +$0.22M |
| Acquisition cost per payer, including placement value | $16 | $37 | $95 |
| Network share of acquisition inputs | 12% | 45% | 78% |

Structural readings:

1. **The public anchors are mutually consistent.** The derived average stake ($37-$59)
   falls within the $10-$75 stakes shown in store screenshots and the $10-$500 range in the
   Terms. Implied payers never exceed sign-ups.
2. **The sign of contribution is undetermined.** It flips on paid-ad spend, Pro revenue and
   whether BrainCandy's distribution is costed. Positive cash contribution appears in 60% of
   draws; once network placements are costed at market CPM, only 16% stay positive
   (EV-BC-227).
3. **Dependence on pre-existing audience is not identifiable.** The "network share of
   acquisition inputs" ranges from under 10% to over 80%. The model treats it as a share of
   *inputs* valued at an assumed CPM; it is not a share of installs or revenue. It is driven
   by three unobserved parameters: placement count, CPM-equivalent price, and paid-ad spend.
   A newcomer buying the same reach would pay an extra ~$0.1M-$2.4M (p5-p95) under these
   assumptions (EV-BC-227, EV-BC-228).

## 5. Hypothesis implications

- **HY-ME-2026-011 (audience confound).** The evidence leans weakly toward supporting it.
  Owned brand accounts are tiny (EV-BC-210). BrainCandy says it ran Steppa through its
  native-post playbook (EV-BC-208). Visible reach is borrowed (EV-BC-229). Against that,
  much of the visible effort is reproducible from zero with cash: pay-per-view creators,
  UGC marketplaces, SEO and referrals (EV-BC-213, EV-BC-214, EV-BC-217). The share of
  outcomes is unresolved (EV-BC-228). Confidence: low.
- **HY-ME-2026-013 (engagement is not demand).** The case cannot test it. It does show that
  headline numbers (views, pools, "paid out") are poor proxies for company economics
  (EV-BC-209, EV-BC-212, EV-BC-221, EV-BC-231). In-app offer holdouts show the company can
  run causal tests for retention offers (EV-BC-216). Direction: qualifies, consistent with
  HY-013. Confidence: low.
- **HY-ME-2026-002 (distribution compounds).** There is no Steppa-specific evidence of a
  falling marginal cost of reach. Reach is repeatedly purchased per view, per video and per
  referral (EV-BC-230). Whether BrainCandy's own network compounds is outside this scope.
  Direction: qualifies, weakly against for Steppa as a standalone. Confidence: very-low.

## 6. Gaps

Real revenue, take-rate realisation, Pro subscriber count, funnel conversion, cohort
retention, fraud and chargeback losses, fixed costs, the inventory and pricing of BrainCandy
placements, paid ad spend, and download time series (Sensor Tower and Apptopia figures are
behind logins). None of these can be closed from public sources reached this session.
