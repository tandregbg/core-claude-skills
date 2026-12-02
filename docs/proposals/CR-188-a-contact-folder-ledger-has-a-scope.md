# CR-188 — A task ledger in a contact folder can be written with its scope

| | |
|---|---|
| **Status** | **Implemented v1.99.1** (2026-12-02) |
| **Contract** | No schema change; `/tasks` catches up with `task_scopes` |
| **Date** | 2026-12-02 |
| **Area** | `skills/tasks/SKILL.md` (scope list, scope detection) |
| **Related CRs** | CR-152 (v2 ledger schema, `contact` scope) |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** CR-152 declared `contact` as a task scope (`ecosystem.yaml:592-599`). `/tasks` still lists only
`root | org | project | personal` (`skills/tasks/SKILL.md:59`, `:368`) and derives the scope from path
depth (`:154`), which can never give `contact`. A ledger inside a contact folder gets the wrong scope,
or no correct value to write, while the index marks CR-152 Implemented.

## Change

1. `/tasks` lists all five scopes, in the same order as `task_scopes`.
2. Scope detection: a ledger under `_contacts/<x>/`, or in a folder whose `_meta.yaml` declares
   `contact:` (CR-185), is `contact`. Path depth decides the other four as today.
3. The CR-152 index row says what this CR finished.

## Not changed

- The ledger schema and the other four scopes.

## Verification

- [H] `/tasks` run in a contact folder writes `scope: contact`.
- [H] `/tasks` run in a project folder still writes `scope: project`.
- [H] `grep -n "root | org | project | personal" skills/tasks/SKILL.md` has no hit without `contact`.

---
Written by Claude Code from decisions taken 2026-12-02.
