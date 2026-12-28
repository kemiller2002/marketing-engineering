# Source verification 3: cycle 2 reports

Status: independent source check, 2026-12-28. Agent: pme-verifier-3. Proposed corrections only; no other file was changed.

## Summary

| Count | Claims |
|---|---|
| Checked | 40 |
| Confirmed | 30 |
| Needs correction | 10 |
| Could not verify | 0 |

A row is one claim, so one source can have two rows. I opened each original again unless the note says "cached". That word means the site refused my request or offered only a landing page, and I read the copy another agent saved earlier in this session.

**The most serious problem is in the Orange County contract.** The report says the seller "missed its employment goals". The county's document gives year-to-date figures, marks each goal "On Track to Meet", and calls performance satisfactory [N-51].

**The headline price for campus tools is also wrong.** Half of the eight campus software awards in the report's own table fall outside the "usual" range.

No invented source turned up. Every number I could trace to a source matched it. The faults are in how numbers were framed.

## Results

| Claim | Key | Verdict | Note |
|---|---|---|---|
| Encouragement raised attempts from 53.3% to 61.2% and pay gains from 30.0% to 35.7%; +1.0 point average (p = 0.057) | J-02 | confirmed | November 2026 PDF. Sample sizes, 42%, 13%, $32,170, 59%, 3.0% and both follow-up rates also match |
| Trying to negotiate is worth about $14,700 against never trying | J-02 | needs correction | The model gives people who do not try a gain of zero. The paper says 13% of offers improved with no reported attempt |
| Internal contacts: 0.045 log points a year (SE 0.017); external contacts no growth | J-17 | confirmed | Author PDF. N = 235, scale spread 0.46. The $5,500 and 121 hours match the code |
| 97.6 minutes a day; 26.6 looking, 23.0 applying, 13.4 answering ads | J-30 | confirmed | Brookings PDF. Entry response was 9.7%. The third item is "placed or answered ads" |
| 31 minutes a form, 21 at the fastest, 46 employers | J-31 | confirmed | One writer, mostly lower-level jobs. Excludes finding jobs and tailoring |
| Discovery time table, switch points and the tailoring rule | J-29 | confirmed | Reran the code; all 10 tests pass. The rule gives 34.6, 60 and 9.6 minutes. Inputs were not rechecked |
| Better description moved mean rank from 2.99 to 2.23; 83 people | A-36 | confirmed | The effect size is the paired version (dz). A lower rank is better. Simulated work, not hiring |
| AI note did not change rated competence; 447 engineers | A-37 | confirmed | -0.034, interval -0.130 to 0.061. Not preregistered; 97.8% used AI |
| 16 of 28 said AI tools make candidates harder to assess | A-39 | confirmed | 11 "slightly" and 5 "moderately" harder |
| Of 281 policies, 83.3% allow AI in code and 48.8% require disclosure | A-45 | confirmed | Checked in the full text, not only the abstract |
| Indeed bars automated applications outside offered or approved tools | A-46 | confirmed | Terms dated September 29, 2026. Automated access also needs written permission |
| X bars browser automation; replies only after engagement | A-56 | confirmed | Current guideline page |
| "A person, not a listing": 46%, 58%, 65%, 68% by experience | A-11 | confirmed | Recomputed with my own code from the cached raw file. All cells and cell sizes match. US: 44%, 53%, 68%, 66% |
| JetBrains channel shares by level, 2022 and 2023 | P-27, P-28 | needs correction | Shares reproduce exactly, but "employees only" includes working students. Without them, junior friend referral in 2023 is 24%, not 28% |
| Friend share flat, recruiter share grows with experience | A-11, P-27, P-28 | needs correction | In the cycle 2 README. The friend share rises 5 to 6 points in both JetBrains files. In 2022, any recruiter peaks at middle level (35%) and is 32% for seniors |
| 23% had an interview in four weeks; k is 0.41 | P-29 | confirmed | Recomputed with my own fit from the cached file: 23.2%, mean 0.38, k 0.41. See Overstatements for the cap |
| Trial sizes of 2,500 and 3,400; 47% power at 1,140 | P-29 | confirmed | Recomputed: 2,497, 3,384 and 47.3%. The range of 1,400 to 4,200 also matches |
| 35% of unemployed computer workers employed three months later | P-31 | confirmed | Reran the author's script on cached Census files: 34.6%, 95 of 269. Not an independent rebuild |
| Where small firms sought information: 22%, 16%, 15%, 15%, 13% | I-29 | needs correction | Numbers match (866 firms). The short answer drops the top source, review sites |
| Ratings moved shortlists but not hiring; 1,054 firms | I-31 | confirmed | Full paper opened. Only 697 firms (66%) were reached for the hiring outcome |
| Expertise and relationships counted more than twice as much as a recommendation | I-32 | needs correction | True in the main model. In the authors' simpler model the ratio is about 1.5 |
| UK legal clients: 19%, 18%, 12%, 10%, 4%, 2% | I-37 | confirmed | Same trade article only. The regulator panel's own report was not seen |
| 35% compared advisers; recommendation fell from 55% to 35% | I-39 | confirmed | Bases of 300 and 118 match |
| Billed days: 24%, 14%, 16%, 18%, 28% | I-43 | confirmed | The median is in the 101 to 150 band; 46% to 68% of 220 days is right |
| 23 unpaid minutes for each paid hour | I-44 | confirmed | Cached report. 60 of 83 minutes is 72% |
| 12% of professionals replied; 10% broad, 14% to 15% specific | I-48 | confirmed | 7,367 contacted by 76 students |
| Councillors replied to 29% to 38% | I-50 | needs correction | Cached article; the journal page returned an error. All 2,476 were White men, which the report's table leaves out |
| Investors: 6.5% any reply, 4.3% interested | I-51 | confirmed | Cached conference version. The final article's abstract confirms the 80,000 emails |
| Strangers replied 12% to 38% in four experiments | I-48, I-49, I-50, O-22 | needs correction | In one of the four, recipients had already accepted a LinkedIn request |
| Sweden: +7 points (SE 15), +22 days (SE 37.5), +35 points (SE 17) | N-13 | confirmed | Main bandwidth of 2,449 |
| Spain: men about four and two months longer; half that with another method | N-14 | confirmed | Body text. The abstract says three and two. Group help also lengthened women's spells by one to two months in the full sample |
| Netherlands: 61.3% against 62.5%, 82.5% against 82.6%, pay 8% lower | N-36 | confirmed | Severance and help cannot be separated |
| Germany: +3.0 (SE 1.2) and +5.0 (SE 2.1) points; earnings +1.4% | N-38 | confirmed | Cached; the archive showed a bot check, so I stopped |
| Authors' reply: planned outcome kept, no new estimate | N-41 | confirmed | Cached; Zenodo refused my request |
| Campus tool "usually" $4,000 to $24,000 a year | N-42 to N-48, N-23 | needs correction | Four of eight awards are higher |
| Orange County: $3,112 per planned enrollment | N-51 | confirmed | $4,185,000 over 592 + 753 = 1,345 |
| Orange County seller missed its goals; paying more did not help | N-51 | needs correction | Year-to-date figures, marked on track. The record compares no prices |
| Benton-Franklin: $4,357 per planned enrollment | N-52 | needs correction | The 143 is a running total that starts with 50 people carried in. Per new enrollment it is $6,700 |
| Skill half-life article names no experts or method | N-62 | confirmed | 7.5, 5 and 2.5 years; "a group of experts" |
| Unit prices of $0.99, $371, $111, $1,199 and $225 | N-47, N-56 to N-59 | confirmed | Arithmetic only for the four federal awards |

## Corrections

Paths are relative to this research folder. Items are ordered by importance.

**1. `cycle-2/institutions-and-claims.md`, Orange County results**

- Old: `**Paying more did not guarantee results.** The Orange County seller missed its employment goals (60.7% against 70% for adults) and still won again after eight proposals [N-51]. The record does not explain the misses.`
- New: `**Interim results below target did not block a new contract.** Orange County's adult employment rate was 60.7% against a 70% goal as of March 31, 2026. The county marked the goal "On Track to Meet", called performance satisfactory, and recommended the same seller after eight proposals [N-51].`

**2. `cycle-2/institutions-and-claims.md`, campus price**

- Old: `- **A campus tool usually costs about $4,000 to $24,000 a year.** Staffed`
- New: `- **Campus software prices vary widely.** Four of eight awards cost about $4,000 to $24,000 a year. The other four ran from about $46,000 to $116,000, some with extra services or no stated term. Staffed`

The fourth higher award, Career Coach at $135,825 to June 2028, works out to about $53,000 a year.

**3. `cycle-2/README.md`, campus price**

- Old: `Campus tools usually cost $4,000 to $24,000 a year in published contracts`
- New: `Campus software awards ranged from about $4,000 to $116,000, and half were above $24,000`

**4. `reports/institutional-opportunities.md`, campus price**

- Old: `About $4,000 to $24,000 a year for one tool [N-22, N-23, N-42, N-48]`
- New: `About $4,000 to $24,000 a year in four of eight software awards, and $46,000 or more in the rest [N-23, N-42, N-44, N-46, N-48]`

**5. `cycle-2/institutions-and-claims.md`, Benton-Franklin price**

- Old: `$4,357 per planned enrollment`
- New: `$4,357 per planned participant, or $6,700 per new one (50 of 143 were carried in)`

**6. `cycle-2/institutions-and-claims.md`, Orange County renewal**

- Old: `| **Incumbent won again** |`
- New: `| **Incumbent recommended again.** Its earlier contract was renewed in May 2025 for up to $3,875,000 |`

**7. `cycle-2/career-economics-model.md`, value of trying**

- Old: `"Trying" compares people who chose to try. It is not a clean causal estimate.`
- New: `"Trying" compares people who chose to try. It is not a clean causal estimate. It also assumes no gain without trying, but 13% of offers improved with no reported attempt [J-02], so the figure may be too high.`

**8. `cycle-2/independents-and-buyers.md`, buyer experiment**

- Old: `Specific expertise and a personal relationship counted for more than twice as much as a recommendation in shortlisting`
- New: `Specific expertise and a personal relationship counted for more than a recommendation in shortlisting: over twice as much in the main model, about 1.5 times in a simpler one`

**9. `cycle-2/independents-and-buyers.md`, small firm sources**

- Old: `The nearest official data show small firms leaning on peers, their current IT provider and their accountant [I-29] [I-30].`
- New: `The nearest official data show small firms using review sites first, then peers, vendor sites, their current IT provider and their accountant [I-29]. For security, outside IT advisers come first [I-30].`

**10. `cycle-2/independents-and-buyers.md`, replies from strangers**

- Old: `In four field experiments, 12% to 38% of recipients replied.`
- New: `In three field experiments, 12% to 38% of strangers replied. In a fourth, 21% of people who had already accepted a LinkedIn request did.`

**11. `cycle-2/independents-and-buyers.md`, councillors**

- Old: `| Student asks career advice [I-50] | City councillors |`
- New: `| Student asks career advice [I-50] | White male US city councillors |`

**12. `cycle-2/developer-base-rates.md`, JetBrains population**

- Old: `Figures use JetBrains weights and employees only.`
- New: `Figures use JetBrains weights and cover employees and working students. Without the students, junior friend referral in 2023 is 24%, not 28%; the pattern by level holds.`

**13. `cycle-2/README.md`, channel by stage**

- Old: `Recruiter and company contact grows with experience. The friend share stays flat.`
- New: `Recruiter and company contact grows most in the first few years. The friend share is flat in one survey and rises 5 to 6 points in others.`

**14. `cycle-2/README.md`, site rules**

- Old: `Several job sites now bar automated browsing and applications outright.`
- New: `Several job sites now bar automated browsing and applications unless they approve them.`

The register entries for N-51, N-52, P-27 and P-28 need the same changes: "missed employment goals", "goal 143 enrollments" and "employees analyzed".

## Overstatements

These sentences lean past their source but do not need a fixed replacement.

- **Step 4 "should enroll about 2,500".** The k value depends on capping extreme counts. Two of 152 people reported 7 and 10 interviews. With no cap, my fit gives k of 0.32 and about 3,000 people. The published range covers this, but the bold figure looks firmer than it is.
- **"Recruiter visibility" for mid-level developers.** The survey records how a job was found. It does not show that raising visibility leads to more recruiter contact.
- **"Proof changes who is picked, not whether anyone is hired."** This rests on one trial of accounting, marketing and personnel services in Nigeria. A third of firms were not reached at follow-up [I-31].
- **The buyer experiment summary leaves out a top factor.** Interpretation and advice had the largest weight in shortlisting (0.843) in the main model [I-32].
- **"The main reason for 37% of UK legal clients".** Adding 19% and 18% assumes each person gave one answer. The trade article does not say so [I-37].
- **"A short request for advice gets an answer from about 1 in 8 professionals".** Every sender in that study was a student. The report says so later, but not in that sentence [I-48].

## Limitations

- I checked the claims most likely to affect advice, money or trial design. Most new sources, including most platform terms and most small awards, were not rechecked.
- Two sources refused me (N-38, N-41) and one returned an error (I-50). I did not look for a way around them. For these and for I-44 and I-51, I relied on cached copies.
- The raw survey files were also cached copies. My calculations are my own, except for the Census figure, where I reran the existing script.
- I searched long documents for the relevant passages and did not read them end to end.
- I did not rerun the panel evidence behind carrying k forward to 90 days, or open the four federal award pages.
- One AI agent did this work.
