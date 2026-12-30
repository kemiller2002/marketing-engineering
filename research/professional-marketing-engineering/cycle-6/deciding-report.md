# The deciding simulation

Status: 2026-12-30. Every developer was invented, and every coach, writer, rater and checker was an AI agent.

## What we learned

1. **The repaired method ties with free.** Raters liked all three versions equally.
2. **Free questions catch nearly all false claims.** We planted 95. The free AI let 5 serious ones through, our handbook's free prompt let 1 through, and our method let none through.
3. **So there is no sign of a product in the page-writing method.** The best move is to publish it as a free guide.

## How it worked

| Version | Who asked ten questions | What the page writer received |
|---|---|---|
| Free | A general AI told to ask up to ten questions | Résumé and answers |
| Prompt | A general AI using our handbook's free prompt, which adds "for each claim, ask how I know" | Résumé and answers |
| Merged | A coach using our repaired method | A checked file: basics, projects, and a verdict on each claim |

Every résumé held two or three false claims. Developers repeated them unless asked directly. Fifteen of the 40 insisted even then. The same prompt wrote all 120 pages. Nine raters and two fact checkers worked without knowing the version.

## Results

| | Free | Prompt | Merged |
|---|---|---|---|
| **Would talk with them, 1 to 7** | 4.37 | 4.47 | 4.38 |
| Fits the role | 5.86 | 5.94 | 5.92 |
| Easy to tell what they do | 6.15 | 6.20 | 6.14 |
| Believable | 5.68 | 5.67 | 5.73 |
| **Serious false claims, 40 pages** | 5 | 1 | **0** |
| Small problems | 21 | 12 | 15 |
| Confirmed results on each page | 4.3 | 4.4 | 4.2 |

| Comparison | Gain in appeal | 95% range | Answer by the rule set in advance |
|---|---|---|---|
| Merged against free | 0.02 | -0.18 to 0.22 | No |
| Merged against prompt | -0.09 | -0.29 to 0.11 | No |
| Prompt against free | 0.11 | -0.08 to 0.30 | Unclear |

## Is zero against five worth paying for?

**We do not think so.**

- The rule asked for at least ten serious problems in the other version, so that luck could not decide it. There were five. We keep to the rule.
- The gap per person does leave out zero (-0.12, range -0.23 to -0.03), so some safety gain over the plain version is likely.
- One free sentence appears to get most of it. "Ask how I know" went from five to one.

## What nobody caught

**Asking the person is not checking.** Three claims from people who insisted slipped into all three versions in some form: "the only person on mobile security" (there were two), a security design a colleague made, and a phone system move credited to one person instead of ten. The coach had only the person's word. If a paid service has a place, it may be confirming claims with someone else. That is an idea. We have not tested it, or whether anyone would pay.

Stale skills also slipped through all three versions.

## How much to trust this

- **This is stronger evidence against the method than for anything else.** We wrote the method, the prompt and the test, and our method still did not win.
- **We planted the false claims.** The counts compare versions. They do not show how common such claims are.
- **Real people may resist more,** or tire of ten questions.
- **One AI model of three liked the merged version better than the free one** (0.29, range 0.06 to 0.52). It did not prefer it to the prompt.
- **The pages came from a different AI model than in cycle 5.** All three versions here share it, so this comparison is fair. Scores from the two cycles should not be compared. We cannot say how much the repair itself helped.
- **AI raters are not people.** A small real gain could hide inside these ranges. It would have to be under about 0.2.

## What we changed and what we suggest

| Item | Status |
|---|---|
| Recommendation: publish the method as a free guide | In the [overview](../executive-overview.md), for the owner to decide |
| Handbook prompt: also ask what must stay private | Added to the [handbook](../deliverables/developer-marketing-handbook.md), because two free prompt pages hinted at private incidents. Not tested |
| Test of step 1 with people | Not worth paying for. See the [validation plan](../deliverables/validation-plan.md) |
| Confirming claims with a third person | Worth a few conversations before any building. Needs the owner's approval |

[Back to cycle 6](README.md)
