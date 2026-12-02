# CR-189 — The agenda is called agenda everywhere and lives with the meeting

| | |
|---|---|
| **Status** | **Implemented v1.99.2** (2026-12-02) |
| **Contract** | No schema change; one file-name keyword, one location rule |
| **Date** | 2026-12-02 |
| **Area** | `skills/preparation/SKILL.md` (save path, previous-preparation lookup), `skills/transcript/SKILL.md` (Step 1.5) |
| **Related CRs** | CR-089 (one term per concept: `agenda`), CR-182, CR-185 (folder outside `_contacts/` names its contact) |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** Since v1.79.0 (CR-089) the agenda file keyword is `agenda` in every language
(`preparation:14`, `:27`, `:489`). Three places still use the old names:
- `preparation:254` saves as `förberedelse`/`preparation`.
- `preparation:113` looks for previous preparations only under those names, so it misses every agenda
  written since v1.79.0.
- `transcript:274` (Step 1.5) looks for the agenda under the same two names.

**[E]** `/preparation` always saves to `_contacts/<contact>/` (`:254`), also for a meeting series kept
in a folder outside `_contacts/` (`:74-80`, CR-185). `/transcript` Step 1.5 looks only in the
summary's target folder (`:270-274`), so for such a series it never finds the agenda.

## Change

1. Writers use `agenda`. Readers accept `agenda`, and also `förberedelse` and `preparation` for
   files written before v1.79.0.
2. `/preparation` saves in the meeting's folder: the contact folder, or the folder whose `_meta.yaml`
   declares `contact:`. That is the folder `/transcript` already searches.

## Not changed

- Existing files are not renamed.

## Verification

- [H] `/preparation` for a series under a venture folder writes `YYMMDD-agenda-*.md` in that folder.
- [H] `/transcript` for the same meeting finds that agenda in Step 1.5.
- [H] `/preparation` for a contact with only a pre-v1.79.0 `förberedelse` file reads it as the previous preparation.

---
Written by Claude Code from decisions taken 2026-12-02.
