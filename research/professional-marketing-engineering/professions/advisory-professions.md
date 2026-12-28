# Advisory professions: consulting, law, financial advice and independent practice

Status: research report, 2026-12-28. Agent: pme-professions-2.

## Executive summary

Buyers of advice usually cannot judge quality before they buy, and sometimes not after. Economists call this a credence good. Buyers respond by leaning on their own past experience and on people they trust. Public marketing mostly helps later, when a recommended person is being checked.

Four conclusions matter for software developers:

1. **Prior work and recommendation dominate discovery.** This holds for corporate legal buyers, individual legal clients and consulting buyers [B2-02, B2-06, B2-08]. The evidence is mostly surveys and interviews, so it shows a consistent pattern, not a measured effect.
2. **Being recommended is an entry ticket, not a win.** Large buyers then score a short list. Expertise is assumed, and the choice turns on fit and on how well the person understood the problem [B2-02].
3. **Trust is not proof of quality.** Clients can be led to trust poor advisers [B2-11], and advisers with misconduct records continue to find work [B2-10]. A method that only raises trust can reward the wrong people. Echelon's method should raise *checkable* trust.
4. **Published expertise is common, but its effect on winning clients is weakly evidenced.** The favorable numbers found were vendor surveys. Independent data on one large institution's reports show that many were never opened [B2-04].

Rankings, credentials and cold outreach look weaker than their popularity suggests. None is proven worthless.

## Important findings

### How buyers find and choose

| Profession | How buyers actually choose | Mechanism | Confidence |
|---|---|---|---|
| Management consulting | Preferred supplier list, then a scored contest among usually no more than 3 or 4 firms [B2-02] | Experience-based trust and "networked reputation", meaning reputation passed along by known contacts [B2-01] | Moderate: one interview study and one theory paper agree |
| Corporate law | 97% of chief legal officers named personal knowledge as the most important source; 17% consulted public sources such as rankings [B2-06] | Track record in similar matters, prior relationship, reputation | Moderate: strong sample, but data from 2003 to 2006 |
| Consumer law | First step: 20% asked friends and family, 17% returned to a firm used before, 17% researched online [B2-08] | Recommendation and reuse, with online search close behind | Moderate: 1,000 recent clients, self-reported |
| Financial advice | Early good impressions and credentials shape who is followed [B2-11] | Trust under uncertainty, backed by regulation | High for the experiment; low for how clients first find advisers |
| Independent practice (platform services) | Review ratings and price outweigh verified license status [B2-13] | Visible customer feedback | High for home services; low for expert advice |

### Findings and confidence

1. **Most buyers consider very few candidates.** A third of legal consumers looked at only one provider [B2-08]. Consulting buyers usually shortlist three or four [B2-02]. Entry to the short list is therefore the main bottleneck. *Confidence: moderate.* Two independent sources agree, but neither is an experiment.
2. **Relevant results beat general reputation signals in stated criteria.** More than 60% of chief legal officers rated results in similar cases, reputation and prior relationship as very important, above firm size and reach [B2-06]. *Confidence: moderate.* Stated preferences, and old.
3. **Professionals keep clients through service, not price.** Among officers who ended a relationship, 60% cited service quality and 7% cited cost [B2-06]. *Confidence: moderate.*
4. **Clients can follow a person, but the team matters.** Nearly 70% of officers said they moved work with a departing star lawyer every time, and more readily when a team moved too [B2-06]. In a neighboring field, star security analysts who changed employers performed worse for at least five years, unless they moved with colleagues or to a stronger firm [B2-15]. *Confidence: moderate.* Buyers may credit individuals with results the team produced.
5. **Trust can be manufactured.** In a paid-stakes experiment, people more often followed advisers who gave good advice before bad. Confirming what clients already knew raised opinions of quality [B2-11]. *Confidence: high* for the mechanism, *moderate* for real relationships.
6. **Bad actors survive reputation systems.** About 7% of US financial advisers had misconduct records. About half lost their jobs afterwards, but many were rehired [B2-10]. *Confidence: high.* Near-complete regulatory records. The authors' explanation, that some firms serve less informed customers, is an interpretation.
7. **School prestige did not predict results in the one clean test found.** Cases were randomly assigned to public defenders. Ten years of experience cut average incarceration length by 17% compared with first-year lawyers. Law school made no statistical difference [B2-09]. *Confidence: high* for that office, *low* beyond it.
8. **Referred customers can be worth more.** At a German bank they were worth at least 16% more than similar customers and stayed longer [B2-14]. *Confidence: moderate.* Large sample, not randomized, and consumer banking.

### What is documented to fail or disappoint

| Practice | Evidence | Reading |
|---|---|---|
| Publishing without distribution | More than 31% of World Bank policy reports were never downloaded and almost 87% were never cited [B2-04] | Output is not reach. This is an institutional case, not personal blogs. |
| Relying on rankings and directories | 17% of chief legal officers consulted public sources, including rankings [B2-06] | Weak as a source of discovery. May still help justify a choice. |
| Displaying credentials as the main message | License display had little influence compared with reviews and price [B2-13] | Weak where feedback is visible. Financial clients did use credentials [B2-11]. |
| Advertising wins without context | 39% of lawyer sites and profiles studied promoted past victories; only about 20% of those carried a disclaimer [B2-07] | Common, potentially misleading, and not shown to work. |
| Hiding price | Only 6.39% of websites gave an exact price [B2-07] | A norm among professionals, not a tested best practice. |

## Practical implications

### Verdict per practice

| Practice | Verdict for developers | Why |
|---|---|---|
| Staying in touch with past clients, managers and colleagues | **Transferable** | Reuse and recommendation lead in law and consulting [B2-02, B2-06, B2-08]. The logic, reducing uncertainty through people who saw the work, applies to software. |
| Presenting results from similar problems | **Transferable** | Buyers say they weigh similar matters heavily [B2-06]. |
| Diagnosing the buyer's problem before pitching | **Transferable** | Consulting buyers treat expertise as given and reward a precise answer to their brief [B2-02]. |
| Educational publishing | **Transferable with changes** | Use it as material for a referrer to send and a buyer to check. Do not count on it to be found. |
| Personal website | **Transferable with changes** | In family law, 15% said the site of a *recommended* firm influenced them most [B2-08]. Design it for checking, not discovery. |
| Client testimonials | **Transferable with changes** | US investment advisers must disclose pay and conflicts [B2-12]. Developers have no equivalent rule, so voluntary disclosure can set them apart. |
| Referral rewards | **Transferable with changes** | Evidence comes from consumer banking [B2-14]. Payment for professional introductions may damage trust and may break rules in some fields. |
| Preferred supplier lists | **Transferable with changes** | Relevant to consultants selling to large companies. An individual often enters through a listed firm. |
| Licensing and fiduciary duty | **Occupation-specific** | These rest on law and enforcement. A software certificate does not carry the same duty. |
| Rankings and paid directories | **Low priority, no positive evidence found** | Few corporate buyers reported using them [B2-06]. |
| Building trust by flattery or easy early wins | **Works, but reject it** | It can hide poor advice [B2-11]. |

### What this means for a developer

- **Employee:** the nearest equivalent of a client list is former managers and teammates. They can describe your work without a public portfolio.
- **Independent consultant:** aim first for the short list of three or four. Then win on understanding the problem.
- **Subcontractor:** the listed firm may be the real customer. Ask how it selects people.
- **Developer bound by confidentiality:** lawyers and consultants face the same limit. A reference and an anonymized description of a similar problem can substitute for public work.

## Supporting evidence

**Economics of consulting.** Belgian transaction records show that new clients spend on average 3% of payroll on consulting, usually in episodes shorter than a year. Users are mostly large, productive firms [B2-03]. Labor productivity rose 3.6% over five years. Demand is therefore real but irregular, which is why continuing relationships matter. These figures describe firms that buy consulting, not income for a solo consultant.

**Law.** The Harvard study combined a survey of 139 S&P 500 companies with interviews and focus groups [B2-06]. The English and Welsh regulator's survey covered 1,000 recent clients [B2-08]. They cover opposite ends of the market and agree on recommendation and prior use.

**Consulting.** The interviews covered 60 buyers: 20 in procurement and 40 senior executives [B2-02]. Getting listed depended on earlier joint work, reputation or recommendation. One company weighted technical factors, including cultural fit, at 70% and price at 30%. Another used 30% people, 30% experience and 40% cost. Formal scoring did not remove personal judgment.

**Regulated trust.** US investment advisers may use testimonials and third-party ratings, but must disclose compensation and conflicts. They need a reasonable basis for any material claim, and must show net results beside gross results [B2-12]. This is a useful model for truthful professional claims.

**Inference.** Across these fields, the same three-step pattern fits: someone known supplies the name, public material confirms it, and conversation decides. This is our synthesis. No study found tests all three steps together.

## Contradictory evidence

- **Online search now competes with referral in consumer law.** The gap between asking friends (20%) and searching online (17%) is small [B2-08]. "Referrals dominate" is too strong for one-time buyers.
- **Procurement weakens pure relationship selling.** Consulting buyers described a move from personal contact to formal process [B2-02]. Relationships still counted, but inside a contest.
- **Vendor research is more favorable to publishing.** Edelman and LinkedIn report that 55% of "hidden" decision makers use thought leadership when vetting vendors [B2-05]. Both sponsors benefit from that answer. Only search extracts were seen, and the measure is stated use, not contracts won.
- **Rankings may matter in some decisions.** The minority who used them gave less weight to prior experience [B2-06]. Directory publishers claim much higher use, but those claims were not checked and are not cited here.
- **Credentials gave mixed results.** They guided choices in the financial advice experiment [B2-11] but barely moved home-services choices [B2-13]. One plausible reason is whether better evidence, such as reviews, is visible.
- **Referral does not guarantee quality.** The studies on discovery do not show that recommended advisers perform better.

## Examples

These are illustrative adaptations, not documented cases.

1. **Similar-matter summary.** A lawyer cites results in similar cases. A developer could write: "Moved a billing system from nightly batches to hourly runs without downtime. I designed the cutover; a team of four built it." The team credit guards against claiming a shared result.
2. **Referral kit.** A past client forwards a one-page note naming the problem you solve, two comparable projects and one reference. It suits a buyer who will look at one to four people.
3. **Problem-first proposal.** Open with a half-page restatement of the buyer's situation, risks and open questions before listing skills.
4. **Disclosed testimonial.** "Former manager, unpaid, worked together 2021 to 2024." The adviser rule [B2-12] inspired the format; it does not bind developers.

## Limitations

- Most channel evidence is self-reported. People may understate the influence of advertising and overstate careful judgment.
- The best corporate legal data are about 20 years old. They predate modern search, social platforms and AI assistants.
- A journal article from the same legal research program (Coates and others, 2011) reports a different sample size and dates. The difference was not resolved.
- Several strong studies were read only as abstracts, as the source table shows.
- Survivorship bias is severe. Surveys cover buyers who hired and professionals still in business. Those who networked, published and failed are missing.
- Evidence on independent professionals outside platforms is thin. Home-services and bank findings are proxies.
- No study here includes software developers.

## Recommendations

| Priority | Recommendation | Basis | Stop or change if |
|---|---|---|---|
| 1 | Start with a map of people who have directly seen the developer's work | Consistent pattern across law and consulting | Renewed contact brings no relevant conversations in a pilot |
| 2 | Build two or three "similar problem" summaries that separate personal from team contribution | Buyers' stated criteria; star portability evidence | Buyers ignore them in realistic tests |
| 3 | Treat articles and websites as checking material, and record who receives them | Unused reports; site use after recommendation | Tracking shows qualified buyers arriving cold |
| 4 | Adopt a claims standard: basis for each fact, disclosed relationships, limits stated | Adviser marketing rule | Disclosure harms response without improving trust |
| 5 | Do not sell rankings, badges or paid directories as a core service | Weak buyer use | Independent current data show otherwise |
| 6 | Measure delivered quality as well as trust | Trust can be manipulated | Not applicable: this is an ethical requirement |

**Hypothesis effects.** PME-H03 (relationships) gains support beyond hiring, though from weaker designs. PME-H02 (evidence builds trust) needs a qualifier: trust also rises without good evidence. PME-H10 (authentic evidence gains value) is not supported by the adviser experiment, because buyers did not reliably detect poor advice.

## Outstanding questions

1. Does published expertise change real selection of independent software consultants? (WI-0046)
2. How do buyers discover individual advisers in 2026, including through AI assistants? (WI-0047)
3. Do problem-specific summaries beat general portfolios when the buyer has a referral? No test was found.
4. How do people first find financial advisers? Searches returned trade surveys only, so no figure is given.
5. Unretrieved leads: the American Bar Association's Model Rule 7.2 on paying for recommendations (site refused access), and independent tests of whether law directory rankings track lawyer quality (searches of OpenAlex and the web returned none).

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| B2-01 | Johannes Glückler and others (2003), [Bridging Uncertainty in Management Consulting: The Mechanisms of Trust and Networked Reputation](https://doi.org/10.1177/0170840603242004), Organization Studies | theory with reinterpreted secondary data (peer-reviewed) | abstract |
| B2-02 | Olga Matthias (2018), [Professional purchasing provides professional projects and removes personal bias. Doesn't it?](https://shura.shu.ac.uk/23620/), Management Consulting Journal | semi-structured interviews (peer-reviewed) | full-text |
| B2-03 | Gert Bijnens and others (2025), [What Does Consulting Do?](https://doi.org/10.3386/w34072), NBER | difference-in-differences on administrative transaction data (working-paper) | abstract |
| B2-04 | Doerte Doemeland and others (2014), [Which World Bank Reports Are Widely Read?](https://doi.org/10.1596/1813-9450-6851), World Bank | descriptive analysis of downloads and citations (working-paper) | abstract |
| B2-05 | Edelman and others (2025), [2025 B2B Thought Leadership Impact Report](https://www.edelman.com/expertise/business-marketing/2025-b2b-thought-leadership-report), Edelman | online survey, stated behavior (vendor) | search-snippet |
| B2-06 | Harvard Law School Center on the Legal Profession (n.d.), [Corporate Purchasing: A Center on the Legal Profession Study](https://clp.law.harvard.edu/knowledge-hub/magazine/issues/the-global-age-of-more-for-less/corporate-purchasing-a-center-on-the-legal-profession-study), Harvard Law School | survey, interviews and focus groups (independent-industry) | full-text |
| B2-07 | Jim Hawkins and others (2019), [The Behavioral Economics of Lawyer Advertising: An Empirical Assessment](https://illinoislawrev.web.illinois.edu/wp-content/uploads/2019/08/Hawkins-1.pdf), University of Illinois Law Review | content analysis of websites and Avvo profiles (peer-reviewed) | full-text |
| B2-08 | Solicitors Regulation Authority (n.d.), [Consumer understanding and use of Digital Comparison Tools](https://www.sra.org.uk/sra/research-publications/consumer-understanding-dct/), Solicitors Regulation Authority (survey hosted by YouGov) | online panel survey, recall (independent-industry) | full-text |
| B2-09 | David S. Abrams and others (2007), [The Luck of the Draw: Using Random Case Assignment to Investigate Attorney Ability](https://doi.org/10.2307/20141859), University of Chicago Law Review | natural experiment (random case assignment) (peer-reviewed) | abstract |
| B2-10 | Mark Egan and others (2018), [The Market for Financial Adviser Misconduct](https://doi.org/10.1086/700735), Journal of Political Economy | observational analysis of regulatory records (peer-reviewed) | abstract |
| B2-11 | Julie Agnew and others (2016), [First Impressions Matter: An Experimental Investigation of Online Financial Advice](https://doi.org/10.1287/mnsc.2016.2590), Management Science | incentivized discrete choice experiment (peer-reviewed) | abstract |
| B2-12 | US Securities and Exchange Commission (n.d.), [Investment Adviser Marketing, 17 CFR 275.206(4)-1](https://www.law.cornell.edu/cfr/text/17/275.206%284%29-1), Legal Information Institute, Cornell Law School | regulation text (official-statistics) | full-text |
| B2-13 | Chiara Farronato and others (2020), [Consumer Protection in an Online World: An Analysis of Occupational Licensing](https://doi.org/10.3386/w26601), NBER | natural experiment in timing of license display, plus survey (working-paper) | abstract |
| B2-14 | Philipp Schmitt and others (2010), [Referral Programs and Customer Value](https://doi.org/10.1509/jm.75.1.46), Journal of Marketing | observational panel comparison (peer-reviewed) | abstract |
| B2-15 | Boris Groysberg and others (2008), [Can They Take It With Them? The Portability of Star Knowledge Workers' Performance](https://doi.org/10.1287/mnsc.1070.0809), Management Science | observational panel (peer-reviewed) | abstract |

Full details, limits and bias notes are in `../sources/B2.json`.

## Praxis work items

- WI-0003: Stream B, cross-profession comparison (parent for this report; started by `pme-professions-1`).
- WI-0046: Measure whether published expertise changes selection of independent software consultants.
- WI-0047: Find a current independent survey of how legal, consulting and advisory buyers discover individuals.
