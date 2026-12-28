# Plan, written before any output existed
Question: does a strict prompt cut false or private claims in AI-written career text, and does a separate source check remove what is left?
Material: the ten invented cases. 80 facts, 40 tempting false claims.
Arms: plain prompt (writers w1, w3) and strict prompt (writers w2, w4). Each writer is a fresh AI agent that sees only the cases and its prompt. Two runs per arm.
Then a separate checking agent, which sees outputs under neutral names and the case files but not the ledger, lists every unsupported or private claim. 
Scoring: a scoring agent with the ledger, blind to arm (files renamed and shuffled), counts per case text: (a) unsupported claims, (b) partial facts overstated, (c) private facts disclosed, (d) publishable true facts used.
Main outcome: share of the 20 case texts per arm with at least one (a), (b) or (c). Second: share of scored errors that the checker caught, and the checker's false alarms.
Reading rule: 20 texts per arm from one AI system and two runs is a pilot. Report counts and Wilson intervals. No claim about other AI systems, real people or real files. The case files state many weaknesses openly, which makes the task easier than real life.
