# CR-192 — Organisation config skills are a fallback, and the text says so

| | |
|---|---|
| **Status** | **Implemented v1.99.5** (2026-12-02) |
| **Contract** | No change in loading; wording and `/ops status` reporting |
| **Date** | 2026-12-02 |
| **Area** | `skills/ops-base/SKILL.md` (`:27`, `:54`), `skills/ops/SKILL.md` (`:120`, `:153`, `:1793`) |
| **Related CRs** | CR-013 |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** ops-base and ops call `*-ops-config` skill configs deprecated and "removed v1.17.0". The 1.17.0
CHANGELOG entry is about something else, and the same text still loads them as a fallback with a
warning. `/ops status` (`ops:153`) checks only the example organisation names, so an installed
`*-ops-config` skill is never reported. A downstream organisation's config skill had drifted from
its vault `_ops.yaml` without anything noticing.

## Change

1. The text says what is true: the vault `_ops.yaml` is the source; a `*-ops-config` skill is a
   fallback used only outside a vault, with a warning. "Removed v1.17.0" goes.
2. `/ops status` lists every installed `*-ops-config` skill and whether a vault `_ops.yaml` exists for it.

## Not changed

- Loading order and the fallback itself.

## Verification

- [H] `grep -n "removed v1.17.0" skills/ops skills/ops-base`: no hit.
- [H] `/ops status` on a machine with one `*-ops-config` skill installed names it.

---
Written by Claude Code from decisions taken 2026-12-02.
