# CR-190 — One name-resolution order, stated once

| | |
|---|---|
| **Status** | **Implemented v1.99.3** (2026-12-02) |
| **Contract** | `contact-meta-schema.md` Resolution Algorithm gains `people[]`; skills reference it |
| **Date** | 2026-12-02 |
| **Area** | `skills/ops-config/contact-meta-schema.md`, `skills/ops/SKILL.md` (Step 1, P2), `skills/transcript/SKILL.md` |
| **Related CRs** | CR-186 (`aliases_within`) |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** The same bare first name can resolve to different people depending on the skill:

| Where | Order |
|---|---|
| `contact-meta-schema.md:210-215` | `aliases_within` > contacts > `team[]` > folder name (no `people[]`) |
| `transcript/SKILL.md:169-177` | file name > `people[]` > contacts with `aliases_within` > `team[]` |
| `ops/SKILL.md:1845-1848`, `:653-655` | `people[]` > `team[]` > contacts, no `aliases_within` |

CR-186 updated `/transcript` and `/preparation` only.

## Change

1. The Resolution Algorithm in `contact-meta-schema.md` is the only order: file name, `people[]`,
   `aliases_within` (longest prefix), contacts, `team[]`, folder name.
2. `/ops` and `/transcript` say "follow the Resolution Algorithm in contact-meta-schema.md" instead of
   restating the order. `/ops` thereby gains `aliases_within`.

## Not changed

- The five `aliases_within` rules from CR-186. Typed queries.

## Verification

- [H] A transcript naming a first name scoped by `aliases_within` resolves to the same person in
  `/ops process` and `/transcript`.
- [H] `grep -n "people\[\]" skills/ops/SKILL.md skills/transcript/SKILL.md` shows references to the schema, not an order.

---
Written by Claude Code from decisions taken 2026-12-02.
