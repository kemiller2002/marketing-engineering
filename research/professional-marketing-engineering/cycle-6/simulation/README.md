# Simulation code and data

All people here are invented. All answers came from AI agents. The code is F#.

| File | What it does |
|---|---|
| [plan.md](plan.md) | The plan, committed before any data |
| Design.fsx | Who writes, rates and checks what, and the page labels |
| Decide.fsx | The decision rule |
| tests.fsx | Fourteen checks: `dotnet fsi tests.fsx` |
| prepare.fsx | Builds unlabeled files for each stage: `dotnet fsi prepare.fsx data writers` |
| analyze.fsx | All results: `dotnet fsi analyze.fsx data` |

The scripts reuse two files from cycles 4 and 5. In `data`, the three `q-` folders hold the questions for each version, `checked` holds the coach's files, and `tasks` holds the instructions each agent received. Models A, B and C in the output are three different AI models.

[Back to the report](../deciding-report.md)
