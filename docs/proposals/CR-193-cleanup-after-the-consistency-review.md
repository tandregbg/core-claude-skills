# CR-193 — Cleanup after the 2026-12-02 consistency review

| | |
|---|---|
| **Status** | **Implemented v1.99.6** (2026-12-02) |
| **Contract** | `ecosystem.yaml` reader/writer lists and `schemas.contact_meta`; no behaviour change |
| **Date** | 2026-12-02 |
| **Area** | argument-hints, `scripts/check-terms.py`, `ecosystem.yaml`, `skills/transcript`, skip lists, `/ops check` order, proposals index, public text |
| **Related CRs** | CR-188 to CR-192 |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened, and the fix

1. **Stale argument-hints** (what the user sees when typing the command): `/inbox` offers `process`,
   not `route` (`inbox:4`); `/tasks` offers `show`, not `list`/`cancel` (`tasks:4`); `/insights` offers
   `normalize`, not `migrate` (`insights:4`); `/outbox` and `ecosystem.yaml` omit
   `close --all-resolved`, which `/ops check` class 4 offers (`ops:1567`). Fix the hints, and extend
   `check-terms.py` to check argument-hints against the subcommand list.
2. **Versions:** `ecosystem.yaml:451` says `contact_meta: "1.1"`, everything else 1.2. `schema_version`
   fields in `ops-config/schema.md` (`:15`, `:1372`) and `base.yaml:5` disagree with the contract;
   align or remove (nothing reads them).
3. **`/transcript` insights template** (`:567-581`): `version: 3`, type `metric`, confidence `consensus`.
4. **Copied skip lists** in analytics (`:68`), insights (`:162`, `:223`), preparation (`:143`) replaced
   by a reference to `walk_skip` (`ecosystem.yaml:1240`).
5. **`/ops check` classes** written in order 1-12.
6. **Reader/writer lists** in `ecosystem.yaml`: `<folder>/_tasks.yaml` adds `/outbox` as writer and
   `/preparation`, `/inbox` as readers; `_meta.yaml` adds `/transcript`, `/preparation` as readers.
7. **Removed skill names** in `transcript:377` and `update-skills:142-143`.
8. **Proposals index:** CR-080 moved to Implemented (v1.88.0); "Highest implemented: CR-070" replaced by
   a pointer to the CHANGELOG. CR-173 was used twice; both keep the number (CHANGELOG and code cite
   the second). The index gets a row for `CR-173-venture-then-project-then-the-entries.md` marked
   "CR-173 (second use), Implemented v1.96.1" and a one-line note that the number was used twice.
9. **Public text names downstream skills:** `/bod` in `ops/SKILL.md:1300` and `ops/project_brief.py:10`,
   `/engagement-ops` as "(bravo-skills)" in `docs/SKILLS-COMPARISON.md:274`, a product name in a
   CR-135 example. Replace with generic descriptions in live skill text and docs; historical CR files stay.
10. **`update-skills` step 3** links a `skills/*/` folder only if it has a `SKILL.md` (as `install` already does).

## Not changed

- Behaviour of any skill.

## Verification

- [H] `scripts/check-terms.py` passes and fails on a deliberately stale hint.
- [H] `scripts/privacy-scan.sh` clean.
- [H] `grep -rn "/bod\b\|bravo-skills\|project-ops\|bravo-ops" skills docs/SKILLS-COMPARISON.md`: no live hits.

---
Written by Claude Code from decisions taken 2026-12-02.
