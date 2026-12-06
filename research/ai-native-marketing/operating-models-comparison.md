# Operating models compared

Scope: a small organization, from a founder-led startup to a small portfolio company, building
marketing capability from zero. Ratings are **inferences** from the evidence cited. They are not measurements.
"Unknown" means no retrieved evidence.

## The four models

1. **Traditional human-led (M1).** A human marketing team plus agencies and freelancers. Software
   is used for tooling only.
2. **Human-led with AI assistance (M2).** The same structure and roles. Individuals use chat
   assistants and copilots. Humans own every workflow step.
3. **AI-native with human governance (M3).** Workflows are designed around agents that run
   research, analysis, drafting, variant generation, monitoring and reporting continuously.
   Humans set strategy, select, approve and remain accountable. No external action happens without approval
   (see [governance-controls.md](governance-controls.md)).
4. **Hybrid distributed creator network (M4).** Distribution and much of the content come
   from independent creators or partner accounts, paid, given equity or affiliated. A small core team
   (with or without agents) coordinates briefs, contracts and compliance.

## Comparison on 12 criteria

| Criterion | M1 Traditional | M2 AI-assisted | M3 AI-native + governance | M4 Creator network | Evidence / basis |
|---|---|---|---|---|---|
| Total operating cost | Highest fixed labor cost | High; same headcount, modest efficiency | Lowest fixed cost; compute is minor and governance labor dominates | Variable; creator fees scale with reach (unknown) | EV-AI-021, EV-AI-022 (model output) |
| Founder time | Low once hired; high hiring burden | Low–medium | **Medium–high.** The founder or a delegate is the approval bottleneck | Medium (relationship management) | Inference; review time per artifact unknown |
| Throughput | Baseline | Higher: tasks 25–40% faster in experiments | Highest for drafts and variants: ~50% more ads per worker for human-AI teams | High reach; output depends on creators | EV-AI-001, EV-AI-003, EV-AI-006 |
| Quality (in-frontier tasks) | Baseline; varies with talent | Higher on average, especially for weaker performers | Comparable or higher on text and CTR proxies *if* humans select | Varies by creator | EV-AI-001, -002, -003, -006, -009 |
| Quality (out-of-frontier) | Baseline | **Risk of degradation**: −19 pp correctness | Same risk unless out-of-frontier tasks are routed to humans | n/a | EV-AI-004 |
| Reliability | Human error; key-person risk | Similar to M1 | Systematic error modes (hallucination 2–24% even when grounded); mitigated by verification gates; high repeatability | Low control over creators | EV-AI-015, EV-AI-023 |
| Creativity (individual piece) | Varies | Higher, especially for less creative staff | Higher per piece | Native to the creator; often high authenticity | EV-AI-005 |
| Originality / diversity across outputs | Highest variance | Lower: homogenization | **Lowest unless actively countered** (diverse inputs, human concept seeds) | High: many independent voices | EV-AI-005, EV-AI-006, EV-AI-027 |
| Commercial outcomes | Unknown in comparison | Unknown | CTR evidence favorable; **conversion, retention and brand unknown** | Unknown here (see DE/BC workstreams) | EV-AI-007, -008, -009, -028 |
| Governance burden | Moderate (ordinary review) | Moderate; shadow use is a risk | **High and explicit**: gates, logs, claim checks | High: endorsement disclosure, contracts, brand safety | EV-AI-016, -018, -019 |
| Error rates | Unknown baseline | Unknown | Unknown for marketing claims; non-zero by benchmark | Unknown | EV-AI-015 |
| Reputational risk | Ordinary | Moderate | **Elevated if AI is visible or undisclosed**: backlash cases, labeling penalties | Creator-misconduct risk | EV-AI-007, -010, -024 |
| Platform compliance | Ordinary | Must label realistic synthetic media | Must label realistic synthetic media; non-disclosure now costs reach on Meta | Creator endorsement disclosure (FTC); AI labels | EV-AI-016, EV-AI-019 |

**Headline.** M3 has the lowest cash cost and the highest throughput, but it buys them
with a governance burden and a homogenization and trust risk that must be designed for. M2 is the
lowest-risk step and keeps most of the measured individual productivity gain. M4 is
the strongest answer to originality and trust, and it is complementary rather than a substitute. The
evidence supports **M3 core + selective M4 distribution + human-led strategy and taste**. Whether M3 matches M1 on
*commercial* outcomes is untested (HY-ME-2026-004 remains unresolved at organization level).

## Illustrative staffing and cost comparison (scenario, not observation)

All rows are **model output** (EV-AI-022) built on retrieved inputs. The labeled
assumptions (A1–A7) carry the uncertainty.

Retrieved inputs:
- BLS May 2025 medians: marketing manager $166,790; advertising and promotions manager $133,660;
  market research analyst / marketing specialist $78,760 (EV-AI-021).
- Anthropic list prices on 2026-12-06 per million tokens (input/output): Sonnet 5.5 $2/$10; Opus 5.5
  $4/$20; Haiku 5.5 $0.10/$0.50; 50% batch discount; web search $10 per 1,000 searches (EV-AI-020).

Assumptions:
- **A1.** Wages only. Benefits and payroll taxes are excluded. A loading of roughly 1.2–1.4× is common practice but
  was **not retrieved**; apply it yourself.
- **A2.** US national medians. They are not location- or seniority-adjusted.
- **A3.** M1 = 1 marketing manager + 2 specialists. M2 = 1 manager + 1 specialist. M3 = 0.5–1.0 FTE
  governance (specialist to manager rate) plus the founder's approval time. Headcounts are design assumptions.
- **A4.** Agent workload ranges from 500 tasks per month (low) to 10,000 (high). A task uses 30k–100k input tokens and 3k–10k output tokens.
- **A5.** Low and mid scenarios use Sonnet 5.5. The high scenario uses Opus 5.5 at 5 searches per task. There is no batch or cache discount, so the figures are conservative.
- **A6.** Engineering setup, SaaS tooling, ad spend, freelance creative and creator fees are **excluded**
  in all models because they are unknown.
- **A7.** The time humans spend reviewing each AI artifact is unknown. It decides whether 0.5 FTE is enough.

Compute arithmetic:
- Low: 500 × (30k in, 3k out) = 15M in × $2 + 1.5M out × $10 = **$45 per month**.
- Mid: 2,000 × (60k, 6k) = 120M × $2 + 12M × $10 = **$360 per month**.
- High: 10,000 × (100k, 10k) on Opus = 1,000M × $4 + 100M × $20 = $6,000, plus 50,000 searches at
  $500 = **$6,500 per month**.

| Model | Human roles (A3) | Annual wages (A1, A2) | Annual AI compute | Founder time | Notes |
|---|---|---|---|---|---|
| M1 | 1 mgr + 2 specialists | 166,790 + 2×78,760 = **$324,310** | ~$0 | Low after hiring | Plus agency and freelance costs (unknown) |
| M2 | 1 mgr + 1 specialist | 166,790 + 78,760 = **$245,550** | ~$540–$4,320 (low–mid) | Low | Seat licenses not priced |
| M3 | 0.5–1.0 FTE governance | 0.5×78,760 = **$39,380** to 1.0×166,790 = **$166,790** | **$540–$78,000** | **Medium–high** (approvals) | Engineering build cost unknown (A6). Review time unknown (A7) |
| M4 | 0.5–1 FTE coordinator + creators | $39,380–$166,790 + creator fees (unknown) | optional | Medium | Fees and equity deals need EC/BC data |

Interpretation (inference): even at the high scenario, compute stays below one
specialist's wage. **The M3 saving comes from headcount, and it only holds if review
time per artifact stays small.** If verification requires near-full rework, which is what the
HY-ME-2026-004 falsification criterion asks about, the saving disappears. That parameter is
measurable in a low-risk internal experiment: time humans spend reviewing agent drafts against drafting from
scratch, with blinded quality grading, and no publication.

## Where AI shows measured advantage, and where the claim is speculation

| Claim | Status |
|---|---|
| Faster drafting and higher grader-rated quality on standard writing | **Measured** (EV-AI-001, EV-AI-003) |
| Largest gains for less experienced workers | **Measured** (EV-AI-002, EV-AI-003) |
| AI image ads match or beat human ads on CTR | **Measured, with conditions** (EV-AI-007, -009; EV-AI-008 is a summary only) |
| Human-AI teams produce more ads, with better copy and worse images | **Measured, preprint** (EV-AI-006) |
| AI-native organizations achieve equal *sales and brand* outcomes | **Speculation**: no evidence retrieved |
| Agents can autonomously run trend, competitive or audience research reliably | **Speculation**: no evaluation retrieved; hallucination benchmarks argue for verification |
| Agents can generate original positioning or cultural timing | **Speculation, and contradicted in spirit** by homogenization findings |
