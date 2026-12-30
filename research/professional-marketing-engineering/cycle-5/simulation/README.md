# Simulation code and data

All people here are invented. All answers came from AI agents. The code is F#.

| File | What it does |
|---|---|
| [plan.md](plan.md) | The plan, with one later addition marked |
| Design.fsx | Who writes, rates and checks what, and the page labels |
| Contrast.fsx | The comparison and the decision rule |
| tests.fsx | Thirteen checks: `dotnet fsi tests.fsx` |
| prepare.fsx | Builds unlabeled files: `dotnet fsi prepare.fsx data writers` (or `raters`, `checkers`) |
| analyze.fsx | All results: `dotnet fsi analyze.fsx data` |

In `data`, q1 and answers1 belong to the free questions version, and q2 and answers2 to the evidence step. `tasks` holds the instructions each agent received. Models A, B and C in the output are three different AI models.

[Back to the report](../evidence-step-report.md)
