# CR-191 — A two-way thread has one writer: /correspondence

| | |
|---|---|
| **Status** | **Implemented v1.99.4** (2026-12-02) |
| **Contract** | `ecosystem.yaml` routing: two-way threads route to `/correspondence` |
| **Date** | 2026-12-02 |
| **Area** | `skills/inbox/SKILL.md` (routing), `skills/ops/SKILL.md` (process, `correspondence.path`), `ecosystem.yaml` |
| **Related CRs** | CR-080 (`/correspondence`) |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** `/inbox` routes an email or chat thread to `/ops process` (`inbox/SKILL.md:59`), which files it
under `correspondence.path` or a `correspondence/` subfolder (`ops/SKILL.md:79`). `/correspondence`
lets the subject decide the folder and appends to an existing thread file it searches for
(`correspondence/SKILL.md:96-108`). `/ops` has no step that looks for the existing file, so the same
thread can become two living files in two folders.

## Change

1. `/inbox` routes two-way threads to `/correspondence`.
2. `/ops process` hands a two-way thread to `/correspondence` instead of filing it. One-way incoming
   material stays with `/ops` as content.
3. `ecosystem.yaml` lists `/correspondence` as the only writer of thread files.

## Not changed

- `/correspondence`'s own folder and append rules.

## Verification

- [H] The same thread dropped twice (once via `/inbox`, once via `/ops process`) ends as one file with two turns appended.
- [H] `grep -n "correspondence.path" skills/ops/SKILL.md` shows a hand-off, not a write.

---
Written by Claude Code from decisions taken 2026-12-02.
