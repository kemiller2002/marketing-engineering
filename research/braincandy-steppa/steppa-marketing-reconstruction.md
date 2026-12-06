# Steppa marketing reconstruction

Status: preliminary, 2026-12-06. Workstream BC part 2 (RQ-BC-03). Records:
`data/artifacts/bc.yaml` (ART-BC-001 to ART-BC-031), `data/sources/bc-steppa.yaml`,
`data/evidence/bc-steppa.yaml`. Founder history and BrainCandy's general operating model
are covered elsewhere (IDs 001-199). This document describes what was shown and said. It
does not estimate effectiveness: views, followers and downloads are not treated as
evidence of incremental demand.

## 1. Product and timeline (observations)

| Date | Event | Evidence |
|---|---|---|
| 2025-12-08 | Steppa released on the US App Store (iPhone and Watch only; advisories: Gambling, Frequent/Intense Contests) | EV-BC-200 |
| 2026-03 to 2026-11 | About 27 app releases (1.1.2 to 1.10.2) | EV-BC-225 |
| before 2026-05-23 | Creator cut default was 10% of the pool, then 5% | EV-BC-205 |
| 2026-06-18 | Switch from a pool-deduction fee (5-15%) to an up-front service fee with "100% of the pool to finishers" | EV-BC-205 |
| 2026-08-03 | First dated blog post. SEO corpus grows to 94 English posts plus 13 locales | EV-BC-217 |
| ~2026-08 | Content Rewards pay-per-view slideshow campaign ($489 budget, now paused) | EV-BC-213 |
| 2026-08-05 | Earned coverage in The Trek | EV-BC-224 |
| 2026-08-10 to 21 | "Big Spenders" challenge: 1,017 entrants, $159K pool. Shared by Daily Loud on 2026-08-31 | EV-BC-211 |
| 2026-10-20 | 38 blog posts published on one day | EV-BC-217 |
| 2026-10-21 | Listed on the Trybe UGC marketplace ($100 per video, 7% of sales) | EV-BC-214 |
| Oct to Dec 2026 | Stated service fee rises from $0.50 + 4% to $0.99 + 5% | EV-BC-204 |
| 2026-11-09 | "Getting started" reward checklist added for new accounts | EV-BC-225 |

## 2. Sample and collection limitations

There are 31 artifacts: 9 store or in-app (listing, 7 screenshots, paywall), 6 owned web
(homepage, partners, reviews, blog corpus, two articles), 5 BrainCandy-hosted (case page,
homepage tile, 3 creatives), 5 third-party social (Daily Loud, Threads, a creator profile, two
YouTube titles), 2 official social profiles, 3 creator programs (Content Rewards, Trybe,
Post Rewards and referral terms) and 1 earned article.

Limitations:
- **TikTok and Instagram post-level content was not collected.** TikTok returns profile
  JSON but no video list. Instagram returned HTTP 429. Threads returned a JS shell, then 429.
- We have **no BrainCandy network post with its account, date, caption, views or
  disclosure.** The three BrainCandy creatives are bare frames hosted on braincandy.xyz
  (EV-BC-226). Which of the network pages carried them, and when, is unknown.
- **Meta Ad Library and TikTok Creative Center were not accessed** (both need interactive
  sessions or logins). Paid distribution is therefore unobserved, apart from a third-party
  tracker score suggesting UGC is used in ads (EV-BC-214).
- **Wayback Machine was unreachable**, so earlier versions of the site and terms are
  reconstructed only from references inside the current terms.
- The web-search budget ran out mid-collection. Men's Fitness and MalwareTips returned
  403 and are recorded only as unverified leads (EV-BC-232).
- No Google Play listing was found. Steppa says it is iOS-only (SRC-BC-207).

## 3. Creative system

**Two registers, one product.**

1. **Owned/brand register** (store, site, paywall, OG image): a cartoon kangaroo mascot
   (headband, sunglasses, bum bag) in warm orange; money-forward copy ("Get PAID to Move",
   "Your Steps -> Your Money", "Stay Sporty and Rich", "Win real cash by walking"); app-UI
   proof of large pools and "+$145 / net profit +$125" outcomes; pun-titled challenges
   ("Legs Miserables: No parole for quitters"); and status framing on the paywall ("serious
   challengers"). See EV-BC-201 and EV-BC-206.
2. **Network/meme register** (BrainCandy creatives, aggregator posts): 4:5 static images
   with black-bar all-caps headlines in news-page style ("WHY GEN Z IS OBSESSED WITH
   'WALKMAXXING'", "...HAS NOW BECOME A SIX-FIGURE COMPETITION", "WALKING IS BECOMING A
   SIDE HUSTLE"). They lean on trend slang, pop-culture imagery, cash stacks and
   result-card overlays ("157% ROI"). The product is often absent or appears as "apps like
   Steppa". BrainCandy describes the method as "native posts, in the voice of the page,
   repeated until the idea was a thing people already knew" (EV-BC-208, EV-BC-226).

Recurring patterns (inference from the sample):

| Pattern | Where seen | Notes |
|---|---|---|
| Money as the headline benefit | store, site, memes, creator brief | Fitness is the means. Cash is the hook. YouTube's description is the exception (EV-BC-201) |
| Competition and status | screenshots 5 and 7, paywall, "Big Spenders - For the Ballers" | Leaderboards, podiums, "winners" |
| Large-number social proof | prize pools ($10K-$159K), participant counts, partner-page totals | BrainCandy itself says meme figures are creative, not results (EV-BC-209) |
| Trend/news framing | walkmaxxing, "side hustle", "harder than it sounds" | Category-seeding before brand mention |
| Humor | puns, mascot, TV-drama still | Low-production, high-volume formats |
| Failure-rate framing | Daily Loud "1 in 9 couldn't make it" | Makes the challenge feel hard (self-efficacy) and the pool feel winnable |
| Candour/trust content | "Is Steppa legit?", curated-reviews disclosure | Answers scam objections in search (ART-BC-012, ART-BC-013) |
| Paid creator long tail | Content Rewards ($1/1K views), Trybe ($100/video + 7%), Post Rewards (per-1K in app) | Faceless slideshows "with ready-to-use prompts" suggest AI-assisted UGC (EV-BC-213) |
| Programmatic SEO | 94 posts, 13 locales, ~20 competitor comparisons, llms.txt | Batch-published (EV-BC-217) |

**Changes over time** (limited by missing dates on social posts):
- **Fee messaging.** "Steppa pays the whole pool to finishers" and the comparisons
  against StepBet/DietBet "keeping 15%" became possible only after the 2026-06-18 model
  change (EV-BC-205, ART-BC-031).
- **Channel mix.** It broadened from network memes and aggregator posts (Aug 2026) to
  pay-per-view clipping (~Aug), SEO at scale (Aug to Oct), and UGC marketplaces and
  in-app Post Rewards (Oct to Nov).
- **Funnel focus.** Late-2026 releases and terms focus on onboarding and activation:
  race demo, progress bar, Getting started rewards, and personalised offers with holdouts
  (EV-BC-216, EV-BC-225).
- **Self-reported metric hygiene.** The site replaced an earlier structured-data claim of
  "4.9 from 8,000 ratings" (the real figure was 4.5 from about 1,190) with a live
  rating (EV-BC-218).

## 4. Financial incentives and regulatory framing

Steppa's legal framing is a **skill contest** ("NOT a gambling service", void where
prohibited, 18+/19+/21+, geo-restriction) (EV-BC-202). The creator brief bans gambling
language and allows only "Bet on yourself". The App Store nonetheless carries a Gambling
advisory. Steppa-associated creative also uses "Wager on your steps" (TikTok bio), "a
chance to earn real cash" (BrainCandy creative) and casino-chip imagery (EV-BC-203). We
read this as a tension between legal positioning and attention-optimised creative. It is
an interpretation, and we have no regulator assessment. An alleged Czech regulator
warning is unverified (EV-BC-232).

Note also that the "earn money" framing describes a transfer between players: finishers
are paid from the stakes of those who fail. In the one real-looking challenge observed,
the average finisher's gain was about $20 on a stake of about $157 (EV-BC-212).

## 5. Disclosure

No sponsorship disclosure was visible in any third-party post we could read (Daily Loud
text). The Post Rewards terms require compliance with "platform rules and law" but do not
explicitly instruct #ad labelling (EV-BC-215). The visible Content Rewards brief does not
mention disclosure (ART-BC-024). Owned web content discloses its self-interest
(ART-BC-012, ART-BC-013).

## 6. What this does and does not show

It shows a coherent, money-led creative system distributed through borrowed reach
(network memes, a 6.8M-follower aggregator, paid creators and referrals), alongside very
small owned brand accounts (EV-BC-210, EV-BC-229).

It does **not** show which channel produced installs, paying users or retention. It does
not show whether any post was incremental (EV-BC-228, EV-BC-231). Survivorship applies:
BrainCandy showcases three creatives, and we did not see the ones that failed.

## 7. Gaps and next steps

- Obtain dated network-post inventories (account, date, caption, disclosure, metrics) for
  the BrainCandy pages. This needs manual browsing or a platform API with authorisation.
- Run Meta Ad Library and TikTok Creative Center queries for "Steppa" manually.
- Pull Wayback snapshots of the terms, site and store listing to date the fee and copy
  changes.
- Verify the Men's Fitness and MalwareTips leads, and determine Daily Loud's commercial
  relationship.
