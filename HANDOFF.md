# Marketing Engineering handoff

## Objective

Build an evidence-based marketing capability, with Praxis as the only work tracker.

## Current state (2026-12-28)

- Praxis 3.27.1 is installed and valid.
- Professional Marketing Engineering research cycles 1 to 6 are complete. Read the [cycle 6 deciding round](research/professional-marketing-engineering/cycle-6/README.md), which recommends giving the method away, the [cycle 5 simulation](research/professional-marketing-engineering/cycle-5/README.md), the [cycle 4 simulations](research/professional-marketing-engineering/cycle-4/README.md), the [cycle 3 summary](research/professional-marketing-engineering/cycle-3/README.md), the [cycle 2 summary](research/professional-marketing-engineering/cycle-2/README.md) and the [cycle 1 handoff](research/professional-marketing-engineering/final-handoff.md).
- No experiment, sale, participant contact or software is authorized.
- The project charter is still a draft: the repository owner has not named an accountable person (WI-0072).

## Validation

```bash
node --test 'scripts/pme/*.test.mjs'
node scripts/pme/lint.mjs
node scripts/pme/build.mjs --check
./praxis registry check
./praxis validate
```

## Working on the research

- Add a source to `research/professional-marketing-engineering/sources/<stream>.json`, then run `node scripts/pme/build.mjs`. It writes missing records and refreshes the readable views. It never rewrites an existing canonical record: edit those directly.
- Record provenance for each new record, as its error message explains.
- Run `node scripts/pme/work-index.mjs` after changing Praxis items.

## Next action

The owner decides on the two cheapest tests (steps 0 and 1 of the [validation plan](research/professional-marketing-engineering/deliverables/validation-plan.md)). Without a decision, take a `ready` item from the [Praxis index](research/professional-marketing-engineering/praxis-index.md), starting with WI-0069 or WI-0066.
