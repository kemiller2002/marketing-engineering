# Human vs agent allocation

## Classes

- **Human-led (H).** A human originates and decides. Agents may supply inputs only.
- **Delegable (D).** Agents may execute end to end. Internal outputs only, no external effect. Humans sample-audit.
- **Delegable with verification (DV).** Agents execute. A separate verifier (an agent or a human, as stated)
  must check the output before it is used for a decision or passed downstream.
- **Requires explicit approval (A).** Any action with an external effect: publication, spend,
  contact, commitment, or a claim made to the public. A named human must approve each instance, or a
  pre-approved bounded template (see [governance-controls.md](governance-controls.md)).

The classes are inferences from the evidence: jagged frontier (EV-AI-004), residual hallucination
(EV-AI-015), homogenization (EV-AI-005, EV-AI-006), liability (EV-AI-023) and the legal weight
of human editorial responsibility (EV-AI-018). They are not tested allocations.

## Activity table

| Activity | AI-native workflow (M3) | Class | Why human participation matters here, or doesn't |
|---|---|---|---|
| Continuous market research | Agents monitor sources on a schedule, extract and tag findings with provenance, and produce a weekly digest | **DV** | Grounded summarization still hallucinates in roughly 2–24% of cases (EV-AI-015). A verifier checks every cited fact against its source before it enters the knowledge base |
| Audience discovery | Agents cluster public conversation, search and reviews into candidate segments and hypotheses | **DV → H** | Agents generate the hypotheses. A human decides which segments to pursue. Real customer conversations stay human-led, because first-hand data matters more as synthetic content grows (EV-AI-014, EV-AI-025) |
| Trend detection | Agents compute signals: velocity and novelty on platforms and in search | **DV** | Detecting a trend can be delegated. *Whether to act on it* (cultural timing, brand fit) is **H**, because timing is part of the non-standardizable core (HY-ME-2026-006) |
| Competitive intelligence | Agents track competitors' public pages, ads libraries, pricing and launches, and diff changes | **D** for collection, **DV** for claims | Claims about competitors that might be used publicly (comparative advertising) need substantiation and legal review (**A**) |
| Content ideation | Agents generate many concepts. Humans seed some concepts and enforce a diversity quota | **H + D** | Homogenization: AI ideas raise individual quality and lower collective diversity (EV-AI-005, EV-AI-006). Humans contribute the outlier concepts and choose among them |
| Content production | Agents draft copy, images and video variants to brief | **DV** | In-frontier quality gains are measured (EV-AI-001, EV-AI-003, EV-AI-006). Image quality was better from human-human teams in one study (EV-AI-006). The "AI look" reduces CTR (EV-AI-007) |
| Creative review | Critic agent pre-screens against brand, claim and platform rules. A human makes the final taste call | **H** (final), **DV** (pre-screen) | Taste and selection are where humans add the most. In Daviet & Nishimura, images were screened by humans for brand standards before testing (EV-AI-009) |
| Experiment design | Agents propose designs, power calculations and pre-registrations | **DV** | Methodology errors are silent. The CM workstream or a human reviews them. Running a live test is **A** |
| Distribution planning | Agents draft channel and calendar plans and budget splits | **DV → A** | The plan can be delegated. Committing budget or scheduling posts requires approval |
| Campaign analysis | Agents pull metrics, run predefined analyses and flag anomalies | **D** (descriptive), **DV** (causal claims) | Causal attribution claims need verification, because agents can over-interpret noise |
| Knowledge accumulation | Agents write structured records with provenance (observed, inferred or generated) | **DV** | Agents must not treat their own generated content as evidence (model-collapse analogy, EV-AI-025) |
| Opportunity identification | Agents rank opportunities against explicit criteria | **DV → H** | Prioritization involves strategy and values. A human decides |
| Decision support | Agents prepare decision memos with evidence, counter-evidence and uncertainty | **D** (memo), **H** (decision) | Accountability stays with humans. The firm is liable for what its systems say (EV-AI-023) |
| Publishing, paid promotion, creator outreach, contracts, pricing or offers, public claims | Agents may only prepare drafts and queue them | **A** (always) | Legal exposure from fake reviews and endorsements (EV-AI-016, EV-AI-017), platform labeling (EV-AI-019), liability for errors (EV-AI-023) and reputational backlash (EV-AI-024) |

## Where human participation produces disproportionate value

These are inferences that follow from the evidence pattern:

1. **Selection and taste under homogenization.** Agents can multiply options cheaply. Humans add the
   most value by choosing among them and by injecting off-distribution ideas (EV-AI-005, EV-AI-006).
2. **Routing at the frontier boundary.** The costly failure is trusting AI on a task outside the frontier
   (EV-AI-004). A human who knows which tasks are out-of-frontier prevents the −19 pp outcome.
3. **First-hand market contact.** Customer interviews, community presence and creator relationships
   produce non-synthetic data and trust that agents cannot generate (EV-AI-014, EV-AI-025).
4. **Accountability and editorial responsibility.** EU law exempts AI text under human editorial control
   (EV-AI-018). Courts and regulators hold the firm responsible (EV-AI-023, EV-AI-016). An approver with
   real authority is a legal function, not only a quality function.
5. **Disclosure framing.** People penalize "AI-generated" partly because they assume there was *no* human
   oversight (EV-AI-010). Credible human involvement may reduce the penalty. This is untested and is a candidate experiment.

## Where delegation is lowest-risk and highest-leverage

Internal, reversible and verifiable work: monitoring, collection, structured extraction, descriptive
analytics, first drafts, variant generation for testing, and memo preparation. These are the tasks where measured
productivity gains are largest (EV-AI-001, EV-AI-002, EV-AI-003) and errors can be caught before they
have an external effect.
