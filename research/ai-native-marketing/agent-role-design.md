# Agent role design

This is a reference design. It is not a deployed system. It does not authorize building production software.
Proposed changes to Echelon systems belong in `requirements/`.

Principles:
1. **Separation of duties.** The agent that produces an artifact never verifies it.
   Verification uses separate context, and where practical a different model or prompt.
2. **Least authority.** Agents get read access and draft-write access only. No agent holds publishing,
   advertising-account, payment or messaging credentials (see [governance-controls.md](governance-controls.md) §1).
3. **Provenance by default.** Every output carries source IDs and an epistemic tag.
4. **Explicit escalation.** When a task is ambiguous, out of frontier or high-stakes, the agent hands it to a human. It does not proceed on a guess.

## Roles and authorities

| Role | Purpose | May | May not | Output goes to | Model tier (cost assumption) |
|---|---|---|---|---|---|
| **Orchestrator** | Breaks briefs into tasks, routes them and tracks status | Create and assign internal tasks; read every queue | Approve anything; change gate settings; act externally | Task board; human owner | Mid (e.g. Sonnet-class) |
| **Researcher** | Continuous market, audience, trend and competitor monitoring | Read public sources; fetch; extract; write source and evidence drafts with provenance | Log in to platforms; contact people; scrape against terms; record unretrieved sources as verified | Verifier | Low–mid; batch where possible (EV-AI-020) |
| **Analyst** | Metrics, experiment analysis, opportunity ranking | Read analytics exports; run predefined analyses; draft memos stating uncertainty | Make causal claims without a verifier pass; change tracking or ad settings | Verifier, then human decision owner | Mid–high |
| **Drafter** | Copy, image, video and variant production to an approved brief | Generate drafts and variants; label AI-use class | Invent claims, testimonials or reviews; use real persons' likeness without a cleared right; publish | Critic and compliance checker | Varies by medium |
| **Ideator** | Concept generation with diversity constraints | Generate concepts; report a similarity metric | Discard human-seeded concepts; self-select finalists | Human creative owner | Mid; high temperature or multiple models |
| **Critic / verifier** | Independent check of facts, logic, method and brand fit | Re-read cited sources; flag unsupported claims; score quality; reject | Edit the artifact to make it pass (it returns the artifact instead); approve external release | Human gate owner (G2/G3) | High tier, different from the producer if possible |
| **Compliance checker** | Rules screen: platform AI-labeling, FTC endorsement and review rules, EU Art. 50 flags, claim classes needing sign-off | Flag; block from the queue pending a human; attach rule citations | Give legal advice as final; clear its own flags | Human gate owner | Mid; rules kept in a versioned checklist |
| **Archivist** | Maintains the knowledge base with provenance | Write structured records; deduplicate; mark superseded entries | Promote generated content to evidence; delete the audit log | Knowledge base | Low |
| **Monitor / sentinel** | Post-release watch: sentiment, platform notices, anomalies | Raise alerts; **request** a pause | Take down or edit content itself (a human executes the kill switch) | On-call human | Low |

Human roles that remain (they may be the same person in a small organization):
- **Strategy owner**: positioning, audience choice, priorities (H).
- **Creative/brand owner**: taste, final selection, G3.
- **Claim owner**: G2 sign-off.
- **Releaser / budget owner**: G4, G5 and the kill switch.
- **Relationship owner**: creators, partners, press (G6).

## Workflow sketch (one content cycle)

1. The strategy owner approves the brief (G1).
2. The researcher and analyst update the evidence. The verifier checks it.
3. The ideator produces concepts, and at least some human-seeded concepts are included. The creative owner shortlists.
4. The drafter produces variants. The critic and compliance checker run independently.
5. The claim owner signs G2. The creative owner signs G3. The releaser publishes (G4).
6. If spend is involved, the budget owner signs G5 with stop criteria.
7. The monitor watches performance. The analyst reports. The archivist records results with provenance.

## Open design questions (for experiments, not assumptions)

- Does a separate model for the verifier measurably improve error detection over self-review?
  Not tested in retrieved evidence.
- How much human review time does each artifact class need (A7)? This is the critical cost parameter.
- Does disclosure wording that conveys human oversight reduce the label penalty (EV-AI-010)?
- Which marketing tasks are outside the frontier for current models (EV-AI-004)? This needs per-task evaluation sets.
