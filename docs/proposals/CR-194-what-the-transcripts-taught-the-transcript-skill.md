# CR-194 — What nine recurring transcript problems taught /transcript

| | |
|---|---|
| **Status** | **Implemented v1.99.7** (2026-12-02) |
| **Contract** | None; skill text in `/transcript` (and one line in `/ops` Step 9) |
| **Date** | 2026-12-02 |
| **Area** | `skills/transcript/SKILL.md` (Step 0.8 new, Steps 1-3, the name checks), `skills/ops/SKILL.md` (summary step, prepared items) |
| **Related CRs** | CR-016, CR-017 (names), CR-085 (raw archive), CR-145 (several recordings in `/ops`), CR-178 (feedback step ids), CR-179 (`[OPEN]`) |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** A vault-wide `/insights compile` on 2026-12-02 grouped the execution feedback `/transcript` and `/ops`
log (`edge_case`, `correction`) into skill patterns, and `/insights propose` turned the nine with five or more
occurrences into proposals. Each is a failure that recurred across folders and months:

| # | Change to `/transcript` | Occurrences |
|---|---|---|
| 1 | Decide whether several recordings are one meeting before summarising (broken call, parallel captures, parts, later same-day recording) | 17 |
| 2 | Every field the recording supplier derives (title, speakers, language, summary) is a hypothesis; the transcript text wins | 16 |
| 3 | A name that matches a known person is checked against that person's context before it binds | 11 |
| 4 | A speaker label with no conversational content is tested as background audio (TV, radio, video) first | 8 |
| 5 | Search the folder's written side sources (mail, cc lists, documents) before flagging a name | 8 |
| 6 | Run the vault's content test when the folder is chosen, not after the file is written | 8 |
| 7 | When a stated fact contradicts the folder's precedent, write both with provenance | 7 |
| 8 | Check meaning-bearing terms against the domain vocabulary, not only names (ASR errors that land on real words) | 6 |
| 9 | When a preparation is linked, the summary names the prepared items that were not taken (also `/ops`) | 5 |

## Change

Apply the nine as written in the generated proposals (`docs/proposals/generated/261202-transcript-*.md`, gitignored
until reviewed), each at the step it names, in the house style. Where two touch the same step (3 and 5, both name
resolution), merge them into one paragraph. A new check that can only ask writes `[OPEN: ...]` in an unattended run
(CR-179).

## Not changed

- The name-resolution order (CR-190), the raw archive contract, the summary template's headings.
- The two 261105 proposals on undiarized input and proper nouns stay separate.

## Verification

- [H] `scripts/check-terms.py` and the test suite pass; the privacy scan is clean.
- [H] A transcript with two parallel captures produces one summary naming both recordings.
- [H] A recording with a TV in the background produces no speaker row for it.

---
Written by Claude Code from decisions taken 2026-12-02.
