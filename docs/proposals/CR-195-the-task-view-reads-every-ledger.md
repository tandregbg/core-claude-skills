# CR-195 — The task view reads every ledger, not only the inbox register

| | |
|---|---|
| **Status** | **Implemented v1.99.8** (2026-12-02) |
| **Contract** | `survey.py` input widens; no schema change |
| **Date** | 2026-12-02 |
| **Area** | `skills/inbox/survey.py`, `skills/inbox/SKILL.md` (the survey view) |
| **Related CRs** | CR-152 (ledger v2, scopes), CR-181 (one review surface) |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** The review surface `_inbox/_uppgifter.md` is built by `survey.py` from `_inbox/_tasks.yaml` alone, and a
vault's rule is that tasks are reviewed only there, never in a separate file. On 2026-12-02 an `/ops check` found 15
folder ledgers with open tasks not updated for 30-270 days (one with 42 open); none appears in the view, so the one
surface where review happens cannot show them.

## Change

1. `survey.py` also reads every local `_tasks.yaml` (skipping the contract's `walk_skip` list and folders whose
   `workflows.task_ledger.mode` is not `local`). Their open tasks join the same grouping (venture -> project ->
   entries) through the same map.
2. A per-row `Källa` cell names the ledger, so a decision in the Godta column is written back to the right file.
3. A ledger whose `last_updated` lags its folder's newest dated file by more than 30 days gets a one-line note under
   its project heading: *the ledger has not been touched since <date>; the folder has moved*. Same threshold as
   `/ops check` class 2.
4. `--inbox-only` keeps today's behaviour.

## Not changed

- The grouping, the proposal per row and the Godta codes. The survey writes no ledger.

## Verification

- [H] On a vault with a stale folder ledger, its open tasks appear in `_uppgifter.md` under their project with the
  ledger named, and the note is shown.
- [H] `--inbox-only` output is byte-identical to today's.
- [H] An `external` ledger folder contributes no rows.

## Rättelse 2026-12-02 (1.99.11)

Read in full, the view grew from 376 rows to 2,750 on the vault it was written for: every open entry of 86 folder
ledgers. The default is now `--folders stale` -- a stale ledger's overdue and P0/P1 entries plus every stale ledger's
note (508 rows on the same vault: 376 inbox, 132 from 19 stale ledgers); `--folders all` is the full read. Decided
2026-12-02 when the full view was offered for regeneration.

---
Written by Claude Code from decisions taken 2026-12-02.
