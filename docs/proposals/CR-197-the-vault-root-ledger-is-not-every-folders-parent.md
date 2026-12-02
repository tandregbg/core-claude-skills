# CR-197 — The vault-root ledger is not every folder's parent in the insight-gap check

| | |
|---|---|
| **Status** | **Implemented v1.99.10** (2026-12-02) |
| **Contract** | None; `/analytics backlog` step 5 |
| **Date** | 2026-12-02 |
| **Area** | `skills/analytics/SKILL.md` (backlog, Detect insight gaps) |
| **Related CRs** | CR-099 (gap exclusions) |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** `/analytics backlog` excludes a folder from *insight gaps* when an ancestor up to four levels holds an
`_insights.yaml` (CR-099). Since `/insights compile` writes skill patterns to the vault-root `_insights.yaml`, every
folder has that ancestor, and the 2026-12-02 run reported **0** gaps. The check can no longer find anything.

## Change

The ancestor rule ignores the vault-root ledger, and any ledger whose active entries are only `skill_pattern`. The
exclusions line reports this cause separately, so the change is visible in the next run.

## Verification

- [H] The next `/analytics backlog` on the same vault reports a non-zero gap count, with the root-ledger cause named.

---
Written by Claude Code from decisions taken 2026-12-02.
