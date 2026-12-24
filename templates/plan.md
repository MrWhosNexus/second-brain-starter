# <Topic>: plan

**Goal:** <one sentence>
**Spec:** `docs/specs/<file>.md`
**Status:** draft / approved / building / done

> For the builder: follow `rules/planning.md` in the second brain. Work top to bottom. Tick a box only after its proof passed, then commit.

## Rules for every task
<Exact limits copied from the spec.>

## Likely trouble
<Up to five inputs or failures most likely to hurt a real user. Each gets a test in the task that owns the code.>

## Task 1: <name>

**Files:** create `path`, change `path`, test `path`
**Uses:** <exact names from earlier tasks>
**Provides:** <exact names later tasks rely on>

- [ ] Write the test: <name and what it asserts>
- [ ] Run it and see it fail: `<command>`
- [ ] Build: <exact function or component, and any fixed values>
- [ ] **Proof:** `<command>` shows `<output>`
- [ ] Commit

## Final check
- [ ] Every "Done when" line of the spec, run in the real program
- [ ] Full test suite: `<command>`
- [ ] Brain updated: page, index, log

## Notes while building
<Surprises, changes to the plan, anything blocked.>
