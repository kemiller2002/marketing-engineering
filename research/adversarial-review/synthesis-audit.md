# Synthesis audit: citation accuracy and overclaiming

Status: independent audit, 2026-12-06. Scope: `reports/synthesis.md` (SYN),
`methodology/theoretical-foundations.md` (TF), `methodology/operating-method.md` (OM),
`methodology/risk-and-ethics-governance.md` (RG), `research/braincandy-steppa/README.md`
(BC), `reports/limitations-and-open-questions.md` (LIM), and the
"Assessment (synthesis, 2026-12-06)" sections of `registers/hypotheses/HY-ME-2026-*.md`
(HY-nnn). Every cited `EV-…` ID was resolved against `data/evidence/*.yaml` (123 distinct IDs, all
of which exist). Each citation was checked against the record's `claim`, `kind` and `confidence`.
The audit does not judge whether the underlying records are true.

Verdicts: **OK**; **imprecise** (minor wording, number, label or scope drift);
**WRONG** (the record does not support the statement, or is about a different topic);
**overstated** (the statement goes beyond the evidence, e.g. an inference or a
source-reported claim presented as an observation, or a causal reading).
"Fixed" means this audit edited the document. "Rec." means a recommendation for the lead.
Hypothesis files were not edited (AGENTS.md §4).

## 1. Citation table

### reports/synthesis.md

| # | Doc | ID | Statement gist | Verdict | Fix |
|---|---|---|---|---|---|
| 1 | SYN exec 1 | EV-BS-012 | dashboards overstate incremental demand | imprecise | Record is about ROI noise and sample size. Only its "selection bias" clause bears on overstatement. Rec.: keep it as support for "measurement is hard" and lean on BS-014 and CM-003 for "overstate". |
| 2 | SYN exec 1 | EV-BS-014 | observational lift overstates RCT lift | OK | — |
| 3 | SYN exec 1 | EV-BS-018 | recall/persuasion and ad weight are not predictive of sales | OK | — |
| 4 | SYN exec 1 | EV-CM-003 | eBay search ads: returns a fraction of observational estimates | OK | — |
| 5 | SYN exec 2 | EV-CE-002 | headline-winner prediction ~57% | OK | — |
| 6 | SYN exec 2 | EV-CE-003 | winners flip on rerun 26–44% | OK | — |
| 7 | SYN exec 2 | EV-AR-005 | "cascade size mostly unexplained" | WRONG | AR-005 is the MusicLab experiment. Cascade predictability is EV-AR-006. **Fixed:** changed to "EV-AR-006; see also EV-AR-005". |
| 8 | SYN exec 3 | EV-BC-013 | Steppa marketed on BrainCandy pages with its own money, labelled "observation" | overstated | The record is a source-reported claim. **Fixed:** label changed to "source-reported company statements and inference". |
| 9 | SYN exec 3 | EV-BC-019 | ~92% partner pages, "all on Instagram" | imprecise | Only the *listed sample pages* are all on Instagram, and BC-019 is an inference. **Fixed:** wording corrected and EV-BC-018 added. |
| 10 | SYN exec 4 | EV-CC-002 | Dropbox S&M ~28% of revenue | OK | — |
| 11 | SYN exec 4 | EV-CC-005 | three filings show 28–62% S&M, labelled "observation" | imprecise | The record is a cross-case inference. **Fixed:** labels now split. |
| 12–14 | SYN exec 5 | EV-AI-001/-002/-003 | measured task-level gains | OK | — |
| 15 | SYN exec 5 | EV-EC-024 | advantage "hinges on human review time" | imprecise | EC-024 has no review-time parameter. Its variables are a time-saving multiplier and a quality penalty. The review-time point comes from EV-AI-022 (a scenario). **Fixed:** EV-AI-022 added and labelled. |
| 16–17 | SYN exec 6 | EV-CM-025, EV-EC-023 | attention, not conversion, detectable; labelled "model output and literature" | imprecise | Both records are model outputs. **Fixed:** literature now attributed to EV-BS-012. |
| 18 | SYN §3 | EV-BC-009 | BrainCandy sells distribution per thousand views | imprecise | BC-009 (the Terms of Service) describes the owned network and the Iris dashboard, not the pricing, which BC-020 carries. Acceptable as co-citation. No fix. |
| 19 | SYN §3 | EV-BC-020 | CPM and equity-for-eyeballs lines | OK | — |
| 20 | SYN §3 | EV-BC-213 | per-view creator programmes are cheap | OK | — |
| 21 | SYN §3 | EV-BC-214 | labelled "observation" | imprecise | Trybe listing is source-reported. Hooks, same-idea-many-pages and programmatic pages were uncited. **Fixed:** EV-BC-021, -201 and -217 added, and the label corrected. |
| 22 | SYN §3 | EV-BC-212 | "in one observed challenge company fees were ~4%" | overstated | Inference/low. It assumes a stakes-only pool and the Oct-2026 fee rule. **Fixed:** now reads "estimated … assuming the pool is stakes only". |
| 23–24 | SYN §3 | EV-BC-016, EV-BC-022 | Slate attribution; disclosure dispute | OK | — |
| 25–26 | SYN §3 | EV-BC-200, EV-BC-203 | Gambling advisory; wagering vocabulary | OK | — |
| 27 | SYN §4 table | EV-CC-001 | Dropbox referral loop | OK | — |
| 28 | SYN §4 table | EV-DE-013 | referral loops "reproducible from zero" | imprecise | The record shows that referred customers are worth more. It says nothing about reproducibility from zero. Rec.: reword or move. |
| 29 | SYN §4 table | EV-CC-033 | owned email lists on expert content; repeated launches | imprecise | The record covers free rulebooks and repeated Kickstarters. It mentions no email list. Rec.: cite CC-045 for expertise-led content. |
| 30 | SYN §4 table | EV-BC-019 | pre-existing audience | OK | — |
| 31 | SYN §4 table | EV-CC-022 | creator fame (Feastables) | imprecise | The record gives only sales and profit. The audience premise is in cases.md and CC-044. Rec.: add EV-CC-044. |
| 32 | SYN §4 table | EV-CC-024 | Prime | OK | — |
| 33 | SYN §4 table | EV-CC-044 | timing shocks | OK | — |
| 34 | SYN §4 table | EV-BC-017 | walkmaxxing as a timing/cultural moment | imprecise | Slate says search interest followed coordinated posts, so the moment may have been *manufactured* rather than exogenous. Only "maxxing" as word of the year counts as an exogenous moment. Rec.: say so. |
| 35–36 | SYN §4 table | EV-DE-008, EV-CC-040 | platform-policy reach | OK | — |
| 37 | SYN §4 table | EV-CM-001 | holdouts on owned channels are reproducible | imprecise | CM-001 shows that observational methods fail. It does not show that owned holdouts are feasible. **Fixed:** EV-CM-014 added. |
| 38 | SYN §4 table | EV-CM-025 | powered conversion tests are infeasible at tiny budgets | OK | — |
| 39 | SYN §4 table | EV-AI-001 | agent-assisted drafting | OK | — |
| 40 | SYN §5.5 | EV-EC-021 | founder labour exceeds contribution in "86–100%" of draws for consumer and publication models | WRONG | EC-021 is about cash vs economic payback. The figure is in EV-EC-020 (0.86–0.996, consumer app/DTC/consumer subscription/research publication). **Fixed:** ID and number corrected. |
| 41–43 | SYN §6 | EV-AI-001/-002/-003 | task gains | OK | — |
| 44 | SYN §6 | EV-AI-006 | human-AI ad teams | OK | — |
| 45 | SYN §6 | EV-AI-009 | "measured … click-through parity or better" | overstated | One firm, reported via INFORMS, confidence low. EV-AI-007 (wins only when the creative does not look AI-made) is omitted. Rec.: label it source-reported and add AI-007/AR-013. |
| 46–49 | SYN §6 | EV-AI-004, -015, -005, -010 | frontier errors, 1.8–24.2% hallucination, homogenization, label penalty | OK | — |
| 50 | SYN §6 | EV-BS-036 | "label/trust penalties" for AI | WRONG | BS-036 is generic persuasion knowledge, not about AI labels. **Fixed:** changed to EV-BS-037. |
| 51 | SYN §6 | EV-EC-024 | compute ≤2.6% of cash | OK | — |
| 52–53 | SYN §7 | EV-AI-023, EV-AI-018 | liability; EU editorial exemption | OK | — |
| 54 | SYN §8 | EV-DE-010 | long-run ad-load harm ≈3× | OK | — |
| 55–56 | SYN §8 | EV-DE-008, EV-DE-009 | single-platform dependency | OK | — |
| 57–58 | SYN §8 | EV-DE-005, EV-DE-018 | list decay ~10–28%/yr | OK | DE-005 is an unsubscribe-only lower bound; acceptable. |
| 59 | SYN §9 | EV-CC-046 | mechanisms recur | OK | — |
| 60 | SYN §9 | EV-CM-010 | small-test winners overstate ~2.4× | imprecise | 2.4× is specific to the ~18%-power design and is not a general factor. Rec.: "can overstate ~2.4× in a typical underpowered design". |
| 61 | SYN §9 | EV-CE-013 | cultural adaptation adds little | OK | — |
| 62 | SYN §10 | EV-AR-007 | measurement overhead | OK | — |
| — | SYN §8 | (none) | "trust built through demonstrated competence and disclosure" | uncited | Rec.: cite or mark as inference. EV-AI-013 and EV-BS-036 are partial support. |
| — | SYN §5.5 | (none) | "Prefer high-value (B2B/professional) offers" | uncited | `research/marketing-economics/results.md` supports this ("high price per customer tolerates zero-cash starts"), but EC-023 (B2B tests take >700 months) and EC-027 (services capped by delivery capacity) qualify it. Rec.: cite both, as model output. |

### methodology/theoretical-foundations.md

| # | Doc | ID | Statement gist | Verdict | Fix |
|---|---|---|---|---|---|
| 63–64 | TF §1 | EV-AR-020, EV-AR-021 | name collision; growth hacking | OK | — |
| 65–68 | TF §2 owned | EV-DE-004, -005, -018, -006 | 0.22%/send ≈10%/yr; 23–28% vendor; gatekeeper | OK | — |
| 69–72 | TF §2 rented | EV-DE-008, -009, -001, -002 | 64–85% engagement drop; ban; zero-click | OK | — |
| 73–75 | TF §2 partner | EV-BC-019, -213, -214 | 92% partner; paid per view or video | OK | — |
| 76–77 | TF §2 trust | EV-DE-010, EV-PM-003 | ad load ≈3×; spillover | OK | — |
| 78 | TF §2 trust | EV-BS-036 | "AI labels" | WRONG | Not about AI. **Fixed:** changed to EV-BS-037. |
| 79 | TF §2 trust | EV-AI-010 | AI labels | OK | — |
| 80–81 | TF §2 content | EV-CE-011, EV-CE-012 | heterogeneous wear-out | OK | — |
| 82 | TF §2 patterns | EV-CM-010 | ~2.4× | imprecise | As in row 60. |
| 83 | TF §2 patterns | EV-CE-003 | 26–44% flips | OK | — |
| 84 | TF §2 | EV-DE-020 | valuation model output | OK | — |
| 85–87 | TF §4 | EV-CM-014, EV-BS-014, EV-BS-018 | MMM data needs; several-fold overstatement; weak sales predictors | OK | — |
| 88 | TF §4 | EV-AR-006 | case narratives: "survivorship" | WRONG | AR-006 is about cascade predictability, not survivorship. **Fixed:** changed to EV-BC-030, which names the survivorship and selection pattern. |
| 89 | TF §4 | EV-CC-044 | outliers coincide with unusual conditions | OK | — |
| 90 | TF §5 | EV-BS-033 | dark patterns double to quadruple sign-ups | OK | — |
| 91–93 | TF §6 | EV-AI-001/-002/-003 | task-level gains | OK | — |
| 94 | TF §6 | EV-AR-007 | measurement cost | OK | — |
| 95–97 | TF §7 | EV-BS-020, EV-AR-005, EV-CM-025 | cumulative advantage; small samples | OK | — |
| 98 | TF §7 | EV-AR-012 | "platforms control delivery and confound A/B comparisons" | WRONG | AR-012 is about AI story-idea homogenization. Divergent delivery is EV-AR-003. **Fixed.** |

### methodology/operating-method.md and risk-and-ethics-governance.md

| # | Doc | ID | Statement gist | Verdict | Fix |
|---|---|---|---|---|---|
| 99–100 | OM §2.1 | EV-DE-008, EV-CC-040 | platform dependency | OK | — |
| 101 | OM §2.2 | EV-CC-001 | product-embedded distribution | OK | — |
| 102 | OM §2.2 | EV-DE-013 | "strongest compounding cases" | imprecise | Value of referred customers is not evidence of compounding. Rec.: "referred customers are worth more (EV-DE-013)". |
| 103 | OM §2.4 | EV-BS-014 | no attribution-only paid media | OK | — |
| 104 | OM §3 | EV-CM-010 | shrink small-test winners | OK | — |
| 105 | RG §1 | EV-BC-022 | disclosure prominence dispute | OK | — |
| 106–107 | RG §1 | EV-BS-033, EV-AI-023 | dark patterns; AI liability | OK | — |
| 108–110 | RG §2 | EV-BC-200, -202, -203 | "not gambling" terms vs gambling creative and advisory | OK | — |
| 111 | RG §2 | EV-AI-016 | FTC 2024 fake-review rule | OK | — |
| 112 | RG §3 R-04 | EV-CM-025 | Goodhart drift | OK | — |
| 113 | RG §3 R-05 | EV-AI-015 | AI factual errors | OK | Benchmark of grounded summarization, used as an illustration; acceptable. |
| 114 | RG §3 R-06 | EV-AI-005 | homogenization | OK | — |
| 115–116 | RG §3 R-08 | EV-PM-003, EV-PM-008 | reputation contagion | OK | — |
| 117–118 | RG §3 R-09 | EV-PM-005, EV-PM-006 | consent perimeter | OK | — |
| 119 | RG §3 R-11 | EV-AR-007 | measurement overhead | OK | — |

### research/braincandy-steppa/README.md

| # | Doc | ID | Statement gist | Verdict | Fix |
|---|---|---|---|---|---|
| 120–121 | BC who | EV-BC-004, EV-BC-005 | @Wasted 2016; Weird Media 45M+ across 15 pages | OK | — |
| 122–124 | BC who | EV-BC-006, -011, -012 | shared brands; no PolarPod link; no funding records | OK | — |
| 125–127 | BC distribution | EV-BC-009, -018, -019 | 92%, Instagram, Iris | OK | The "historical averages" quote is in BC-020, which is cited in the next sentence. |
| 128 | BC distribution | EV-BC-020 | equity for eyeballs | OK | — |
| 129 | BC distribution | EV-BC-021 | "one idea, many pages", "the same day in each page's voice" | imprecise | Those phrases are not in the BC-021 claim text (operating-model.md quotes them under BC-021). Rec.: extend the BC-021 claim or cite the source directly. |
| 130–132 | BC Steppa | EV-BC-013, -014, -200 | founder's app; listing; release | OK | — |
| 133–134 | BC Steppa | EV-BC-207, -208 | company-reported figures | OK | — |
| 135 | BC Steppa | EV-BC-212 | "in one observed challenge fees were ~4%" | overstated | Inference/low. **Fixed:** now "estimated … assuming stakes-only pool". |
| 136–137 | BC Steppa | EV-BC-220, -221 | ~$90K estimate; likely Pro only | OK | — |
| 138–140 | BC creative | EV-BC-213, -214, -215 | per-view (~$0.82/1K = $489/596.1K), per-video, Post Rewards | OK | — |
| — | BC creative | (uncited) | money-led hooks, mascot, news-style memes without product, referral credits, programmatic search | uncited | **Fixed:** EV-BC-201, -226, -230 and -217 added. |
| 141–143 | BC creative | EV-BC-200, -202, -203 | wagering vocabulary vs legal framing | OK | — |
| 144–145 | BC scrutiny | EV-BC-016, EV-BC-022 | attributed Slate claims | OK | — |
| 146–147 | BC learn 1 | EV-BC-227, EV-BC-228 | 12–78% scenario; 16% positive cash contribution | OK | — |
| 148–149 | BC learn 2 | EV-BC-213, EV-BC-214 | tactics "can be bought from zero", including programmatic pages | overstated | The records cover paid creator programmes only. **Fixed:** EV-BC-217 added for the pages. "Can be bought from zero" is still a judgment call (Rec., see R6). |
| 150 | BC learn 3 | EV-BC-230 | heading "Reach is rented, not compounding" | overstated | BC-230 is inference/low ("suggesting … no public data shows marginal reach cost over time"). Rec.: "Reach appears to be re-bought, not compounding". |
| 151 | BC learn 3 | EV-BC-019 | one platform | OK | — |

### reports/limitations-and-open-questions.md

| # | Doc | ID | Statement gist | Verdict | Fix |
|---|---|---|---|---|---|
| 152 | LIM §1 | (count) | "~31% partially-verified" | imprecise | 134/416 = 32.2%. **Fixed:** changed to ~32%. The "12 unverified-recall or unavailable" count (9+3) is OK. |
| 153 | LIM §1 | (count) | "13 failure cases" | imprecise | failures.md lists 11 (cases 26–36). The comparative-companies README says "13 failure or partial failure". Rec.: "11 failure cases (13 including partial)". |
| 154–155 | LIM §3 | EV-CE-002, EV-AR-005 | low predictability ceiling | OK | The ceiling itself is in CE-003. **Fixed:** EV-CE-003 added. |
| 156–157 | LIM §3 | EV-CC-002, EV-CC-005 | organic does not replace paid | OK | — |

### Hypothesis assessment sections (not edited; corrections proposed in section 3)

| # | Doc | ID | Statement gist | Verdict | Fix |
|---|---|---|---|---|---|
| 158–159 | HY-001 | EV-CM-001, EV-CM-002 | "methods for loops exist and are well documented" | imprecise | Both records show that measurement is hard or observational methods fail. Rec.: "RCT/holdout methods exist but are expensive and noisy (EV-CM-001, EV-CM-002)". |
| 160–166 | HY-001 | EV-AR-010, -026, CE-002, CE-003, AR-005, BS-012, AR-007 | as stated | OK | — |
| 167–169 | HY-002 | EV-CC-001, EV-CC-033, EV-DE-013 | product-embedded distribution and owned lists | imprecise (CC-033) | CC-033 does not mention lists. |
| 170–175 | HY-002 | EV-CC-002, -005, DE-005, -010, -018, BC-230 | offsets | OK | — |
| 176 | HY-002 | EV-EC-025 | 96–100% vs 0% | OK | — |
| 177–179 | HY-003 | EV-PD-002, -003, -008 | network confound 9%→40%; delivery risk | OK | — |
| 180 | HY-003 | EV-DE-016 | "pre-launch interest correlates with outcomes" | imprecise | The record is about founder Facebook network size, not measured interest. |
| 181–182 | HY-003 | EV-DE-021, EV-EC-026 | no CAC evidence; ≥94% / 0–55% | OK | — |
| 183–186 | HY-004 | EV-AI-001/-002/-003, -006 | task gains; ad creative | OK | — |
| 187 | HY-004 | EV-AI-009 | "matched or beat human creative" | overstated | Single-firm, source-reported, low confidence. EV-AI-007 and EV-AR-013 (conditional on not looking AI-made) are omitted. |
| 188–190 | HY-004 | EV-AI-022, -004, -015 | scenario; frontier; hallucination | OK | — |
| 191 | HY-004 | EV-EC-006 | labelled "economics model output" | imprecise | EC-006 is an inference from list prices, not a model output. |
| 192 | HY-004 | EV-EC-024 | "AI-native beats traditional" | imprecise | The record says "AI-assisted production … with equal hours and budget". |
| 193–195 | HY-005 | EV-CC-046, EV-CM-010, EV-CE-013 | as stated | OK | — |
| 196–200 | HY-006 | EV-CE-002, -003, BS-018, BS-020, AI-005 | as stated | OK | — |
| 201–206 | HY-007 | EV-BS-020, AR-005, AR-006, CC-044, CC-022, CC-024 | as stated | OK | EV-BC-030 (survivorship) could be added. |
| 207–210 | HY-008 | EV-CC-045, CC-025, AR-010, CM-025 | niche support; proxies | OK | — |
| 211 | HY-008 | EV-EC-021 | small-org advantage from low burn and high ACV | imprecise | EC-021 is about cash vs economic payback. The low-burn/high-ACV statement is in results.md and has no EV record. |
| 212–213 | HY-008 | EV-EC-023, EV-EC-027 | 38 to >700 months; capacity cap | OK | — |
| 214–219 | HY-009 | EV-PM-003, -004, -005, -006, -008, -001 | as stated | OK | — |
| 220–224 | HY-010 | EV-PD-009, -010, -011, -005, -006 | as stated | OK | — |
| 225 | HY-010 | EV-AR-008 | "content audiences may differ from buyers" | imprecise | eBay: loyal users absorb spend but are least incremental. This is an analogy, not evidence about content audiences. EV-PD-002 (audience provenance) fits better. |
| 226–232 | HY-011 | EV-BC-007, -013, -018, -019, -016, -227, -228 | as stated | OK | — |
| 233–234 | HY-011 | EV-BC-213, EV-BC-214 | "much of the visible tactics could be bought from zero" | overstated | The records cover only paid creator programmes (a $489 programme and a source-reported listing). They say nothing about effectiveness. |
| 235–240 | HY-012 | EV-DE-001, -002, -008, -009, CC-040, DE-006 | as stated | OK | — |
| 241–245 | HY-013 | EV-BS-012, -013, -014, -018, CM-003 | "observational lift vastly overstates" | OK | EV-CM-001 notes that observational methods sometimes underestimate; see R1. |
| 246–251 | HY-014 | EV-BS-007, CE-011, CE-012, DE-010, CC-047, AI-027 | as stated | OK | — |
| 252 | HY-015 | EV-BS-036 | "AI labels reduce trust" | WRONG | Generic persuasion knowledge, not about AI. |
| 253 | HY-015 | EV-BS-037 | AI headline labels | OK | — |
| 254 | HY-015 | EV-AI-007 | "AI labels reduce … clicks for ads" | imprecise | The record concerns an AI *look* (colour saturation), not a label. |
| 255–256 | HY-015 | EV-AI-010, EV-BS-038 | as stated | OK | — |
| 257–258 | HY-016 | EV-CE-017, EV-CE-016 | as stated | OK | — |

**Totals (258 citation instances plus 6 uncited or count statements):**

| Verdict | Count | Notes |
|---|---|---|
| OK | 215 | — |
| imprecise | 26 | 7 fixed; the rest are recommendations, 9 of them in hypothesis files |
| WRONG | 7 | 6 fixed; HY-015 not fixed, hypothesis files are out of scope |
| overstated | 10 | 3 fixed, 2 partly fixed |
| uncited statements | 3 | 1 fixed |
| count errors | 2 | 1 fixed |

## 2. Red-team findings (ranked by severity)

### High

**R1. "Systematically overstate" (SYN exec 1) is stronger and broader than the evidence.**
EV-CM-001's own record says observational methods "generally overestimated (and in some cases
significantly underestimated)". All cited studies concern paid media at large
advertisers. HY-013's own assessment says the claim is "untested for organic
engagement". Proposed text: "attention, engagement and attribution metrics are unreliable
guides to incremental demand; in the paid-media studies retrieved they more often
overstate it (literature; …). Untested for organic engagement."

**R2. Hypothesis statuses diverge from the adversarial verdicts without saying so.**
`hypothesis-falsification.md` rates HY-001, -002, -005, -008, -014 and -015 **weakened**, and
HY-003, -006, -009 and -016 **untestable-as-stated**. The synthesis table shows HY-006 as
`supported/medium` while its own assessment concedes "untestable as originally worded". The
LIM §3 table puts HY-002 and HY-005 under "Theoretical (plausible, untested)" rather than
"Contradicted or weakened". This is allowed, since consensus is not required, but the disagreement
should be stated, not absorbed. Rec.: add an "Adversarial verdict" column to the SYN
hypothesis table, and move HY-002 and HY-005 to the weakened column in LIM or note the dissent.

**R3. A key piece of pro-program evidence is omitted: EV-AR-011.** Bing experiments show
fat-tailed idea quality, which favours many cheap, low-powered tests. This is the main counter-position
in D-01 and D-08 and bears directly on HY-008 and on the "measurement unaffordable" argument. The
synthesis gives only the pessimistic half (EV-AR-007, EV-CM-010, EV-CM-025). Rec.: add it to
SYN exec 2 or §10 and to the HY-008 assessment.

**R4. The AI trust evidence is presented one-sidedly.** SYN §6 lists only penalties. HY-015 omits
EV-AR-013 (no average CTR disadvantage in a large live deployment), EV-AI-013 (disclosure
*raised* trust, a preprint) and EV-AI-012 (mixed: trust down, watch intention up). The
adversarial README headline 4 states that "the unconditional trust penalty is contradicted in live
data". Rec.: see the HY-015 text in section 3, and add AR-013 to SYN §6.

**R5. The "Reproducible from zero" column (SYN §4) is inference presented as evidence.** Every
cited case (Dropbox, Sine Nomine) started from a non-zero position. No retrieved evidence shows
any listed capability being reproduced from zero; that is what the experiments are for. Rec.:
retitle the column "Plausibly reproducible from zero (inference; untested)".

### Medium

**R6. BrainCandy: "transferable tactics are cheap; its advantage is not" and "can be bought from
zero".** Cheapness is shown for one $489 clipping programme (EV-BC-213) and one source-reported
listing (EV-BC-214). Their contribution to Steppa's installs is unknown (EV-BC-228). Cheap to
buy does not mean cheap to make work. Rec.: append "their effect without the owned network is
unknown" in SYN exec 3. The BC README already says this in learning 2, but the
synthesis does not.

**R7. The ~4% fee estimate depends on the fee regime.** EV-BC-204/-205 show that before 2026-06-18
Steppa took 5–15% of the pool, and that the service fee rose to $0.99 + 5% by December 2026. EV-BC-212's own
limitation says the "actual model for that challenge [is] unknown". Fixed wording now says
"estimated"; the lead may also want to add "(fee regime of that challenge unknown; EV-BC-205)".
The "more than an order of magnitude" overstatement claim in the BC README still holds under all
regimes (≤15%).

**R8. SYN §5.5 "Prefer high-value (B2B/professional) offers" is uncited and partly
contradicted.** EC-023 shows B2B conversion tests need more than 700 months at ≤$1k/month. EC-027 caps
professional services by delivery capacity. results.md warns that B2B SaaS results are among the least
trustworthy (driven by unbenchmarked organic-yield inputs). Rec.: cite these and soften the wording to
"high-value offers tolerate zero-cash starts in the model (model output); they are also the
hardest to test".

**R9. Only 3 of the 10 unresolved disagreements are preserved.** The SYN section omits D-03
(platform A/B tests give non-transferable answers), D-05/D-10 (whether HY-011 is worth
pursuing), D-06 (AI homogenization vs parity), D-08 (content volume) and D-09 (rising CAC
untraceable). It also says sharper wordings were "adopted". Only HY-001 and HY-006 have an
"Operational form" section, and HY-001's title and statement still promise "more predictable
commercial outcomes". The adversarial review recommended rewordings for HY-001, -002, -003, -005, -006,
-009 and -016 and splits for HY-012 and HY-015. Rec.: change "adopted sharper wordings" to "adopted operational forms
for HY-001 and HY-006; others pending", and link the full list.

**R10. D-04 (costing the stack) is not done, yet SYN §12 and the roadmap propose building
Mercatus capabilities.** Rec.: make the costed-stack exercise a precondition in §12.

### Low

**R11.** EV-CM-010's 2.4× is design-specific. It is used as a general factor in SYN §9, TF §2 and HY-005.
**R12.** EV-BC-017 (walkmaxxing) is used as an exogenous "timing shock" (SYN §4), but Slate's account suggests the moment was
manufactured by the coordinated posts. That makes it evidence for HY-011, not for luck.
**R13.** The LIM failure-case count (13 vs 11) is ambiguous.
**R14.** EV-AI-009 is used as "measured" evidence in SYN §6 and HY-004, but it is a source-reported claim
from one firm with low confidence.

## 3. Proposed hypothesis-assessment corrections (for the synthesis function)

- **HY-015:** replace "AI labels reduce trust and clicks for news and ads (EV-BS-036,
  EV-BS-037, EV-AI-007, EV-AI-010)" with: "AI labels reduce perceived accuracy and
  sharing of news headlines (EV-BS-037, EV-AI-010), and AI images that look AI-made lose
  click-through (EV-AI-007); but a large live deployment found no average CTR penalty
  (EV-AR-013), and one small preprint found disclosure raised ad trust (EV-AI-013)."
- **HY-010:** replace "Selection threat: content audiences may differ from buyers
  (EV-AR-008)." with "Selection threat: signals from an existing audience are confounded by
  its provenance (EV-PD-002); by analogy with search ads, the most reachable users can be
  the least incremental (EV-AR-008)."
- **HY-003:** replace "Pre-launch interest correlates with outcomes (EV-DE-016)" with
  "Pre-launch founder network size correlates with crowdfunding outcomes (EV-DE-016,
  EV-PD-002)".
- **HY-004:** replace "AI ad creative matched or beat human creative on click-through
  (EV-AI-006, EV-AI-009)" with "AI-assisted ad creative matched or beat human creative on
  click-through in one large experiment (EV-AI-006) and one source-reported single-firm
  case (EV-AI-009), but only when it did not look AI-made (EV-AI-007)". Also replace
  "Economics model output (EV-EC-006, EV-EC-024): AI-native beats traditional" with
  "Compute-cost inference (EV-EC-006) and economics model output (EV-EC-024): AI-assisted
  production beats traditional (equal hours and budget)".
- **HY-001:** replace "are well documented (EV-CM-001, EV-CM-002)" with "exist but are
  expensive and noisy, and observational shortcuts often fail (EV-CM-001, EV-CM-002)".
- **HY-008:** replace "(EV-EC-021, EV-EC-023, EV-EC-027)" with "(EV-EC-023, EV-EC-027;
  low-burn/high-ACV point from `research/marketing-economics/results.md`)", and add
  "Fat-tailed idea quality favours many cheap tests (EV-AR-011)."
- **HY-011:** replace "Much of the visible tactics could be bought from zero (EV-BC-213,
  EV-BC-214)." with "Some visible tactics, such as paid creator programmes, can be bought from zero
  (EV-BC-213, EV-BC-214); their effect without the owned network is unknown (EV-BC-228)."

Validator after edits: `python3 tools/validate.py --check` → issues=0.
