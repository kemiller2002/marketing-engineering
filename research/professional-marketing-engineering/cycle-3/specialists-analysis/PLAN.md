# Analysis plan: breadth, pay and unemployment among employed developers (WI-0042)

Written before any table or model linking breadth to an outcome was run. Seen beforehand: column names,
option counts, item coverage by employment status, and the overall pay distribution.

Data: Stack Overflow Developer Survey raw files, 2021 to 2026 (six cross-sections, no person link).

## Samples
- Pay: professional developers (2026: "create code as a primary part of my job") who are employees, not
  self-employed (alone or combined) and not students, with a language answer, experience and converted pay.
  2021 to 2024: full-time only. 2025 and 2026 do not separate full-time from part-time.
- Pay cleaning: at least 1,000 USD a year and within 0.1 to 10 times the country-year median.
- Unemployment: professional developers under 65 (2021 to 2026 age bands), employees or not employed; no self-employed, no students.
  2021 to 2024: not employed AND looking. 2025 and 2026: "Not employed" only (looking is not recorded), so a different measure.

## Breadth (each scaled to mean 0, SD 1 within year and sample; higher = broader)
- D1 languages: log(1 + number of general-purpose languages used in the past year), excluding HTML/CSS, SQL, shells,
  VBA, Node.js and write-ins. CORE.
- D2 families: effective number of technology families (1 / Herfindahl index) over languages and web frameworks. CORE.
- D3 roles: number of developer roles held (2021, 2022, multi-select); number of weekly work activities (2026).
- D4 label: "full-stack" against "back-end or front-end" (2023 to 2026, one role allowed). The nearest thing to a
  self-chosen generalist label.
- D5 concentration at fixed volume: D2 entered together with D1 and the total number of tools.

## Models
- Pay: OLS on log pay. M1 (main): country, experience bins, age band, education, company size, remote status
  (not asked in 2021), people manager where asked. M0: country and experience only. M2: M1 plus role (single-role years).
- Unemployment: linear probability, percentage points. Country, total years of coding, age, education.
  Professional experience, company size and remote status were not asked of the unemployed in most years.
- Countries under 50 usable answers are pooled. Robust (HC1) 95% intervals. Years pooled by random effects.
- Bands: under 5, 5 to 9, 10 to 19, 20 or more years of professional experience.

## Checks
- Negative control: number of workplace chat tools used (2022 to 2026). If this "predicts" pay like D1, box ticking or
  employer type explains much of the result.
- Second negative control: languages wanted but NOT used. Wanting is not a skill.
- Shape: narrow (1), 2 to 3, 4 to 5, 6 or more languages.
- D1 counting every ticked language, including SQL, HTML and shells.
- Country split: United States only; everyone else.
- Does breadth predict whether pay is reported at all?

## Decision rules, fixed now
- Consistent across years: same sign and interval excluding zero in at least 4 of 6 years (at least 3 of 4 if fewer years).
- Worth acting on: at least 3% pay per SD, or at least 1 percentage point of unemployment per SD.
- Robust conclusion: D1 and D2 agree in sign, both consistent, and larger than the negative controls.
- Any sign flip between definitions is reported as a flip. PME-H04 changes only on a robust conclusion about display;
  since these data measure tools used, not presentation, the most they can do is qualify it.
