# Simulation code and data

All people here are invented. All answers came from AI agents. The code is F#.

| File | What it does |
|---|---|
| [plan.md](plan.md) | The plan, with two later additions marked |
| Stats.fsx | The calculations |
| tests.fsx | Ten checks: `dotnet fsi tests.fsx` |
| step0.fsx | Agreement: `dotnet fsi step0.fsx data/easy-cases ../../cycle-3/test-kits/fact-ledger.json` or `data/hard-cases` |
| step1.fsx | Page scores: `dotnet fsi step1.fsx data/pages 12` |
| packets.fsx | Builds blinded rater packets: `dotnet fsi packets.fsx data/pages` |

In `data`, files named m1 to m4 used the method and c1 to c4 did not. Part "a" was saved before the options were shown, and part "b" after. `check-key.csv` says which page the checker saw as X. In step1.fsx, A, B and C stand for the three AI models.

**Do not show the hard cases or options to anyone who may rate them later.**

[Back to the report](../simulation-report.md)
