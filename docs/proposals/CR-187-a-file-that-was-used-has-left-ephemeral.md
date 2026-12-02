# CR-187 — A file that was used has left `.ephemeral/`

| | |
|---|---|
| **Status** | **Proposed** (2026-12-01) |
| **Contract** | One new `/ops check` finding, one drop-time question; no schema change |
| **Date** | 2026-12-01 |
| **Area** | `skills/ops/SKILL.md` (`/ops check` check 6), `skills/ops-base/SKILL.md` (`.ephemeral/` contract), `skills/inbox/SKILL.md` (drop-zone question, CR-169) |
| **Related CRs** | CR-024 (`.ephemeral/` and `_inbox/.files/`), CR-169 (drop-zone question, aging) |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** The `.ephemeral/` contract already says it: *taking anything out is a MOVE, and the moment a file
is read, cited, attached or acted on it has a destination and leaves in the same action.* It was not
followed. A sweep of one vault found **72 entries, about 790 MB**, most older than the 14-day mark;
**29 of them had a clear home** (customer-delivered logos, a signed-off translation review, board and
monthly reports, a 500 MB partner archive, source files that vault documents cite by name).

**[E]** The typical failure: a session reads a contract from `.ephemeral/`, writes its text and a review
into the right contact folder -- and leaves the original where it was. Nothing notices. The rule lives
in ops-base, but ad-hoc conversation work runs no skill step that applies it.

**[E]** The only safety net, `/ops check` check 6 (older than 14 days), is part of a manual weekly
routine. When the routine is skipped, nothing ages out and nothing is reported.

**[E]** Files with a vault destiny are dropped into `.ephemeral/` instead of `_inbox/.files/` -- the
drop-zone question of CR-169 is not asked when the user drops a file by hand and names it in chat.

## Change

1. **`/ops check`, new finding in check 6: *used but not moved*.** For each entry in `.ephemeral/`,
   search the vault's text surfaces (same scope and skips as the vault-level check) for the entry's
   file name or stem (stems under 10 characters only on an exact file-name match, to avoid generic
   words). A hit means the file was used and has a destination: report it with the citing file as the
   proposed destination. Age does not matter for this finding -- a 2-day-old used file is already late.
2. **ops-base, `.ephemeral/` contract: the session rule made explicit.** *When you read a file from
   `.ephemeral/` in order to act on it, the same response moves it (renamed to the slug contract) to
   its destination, or says why it stays.* A read with neither is the failure the contract names.
3. **Drop-time question in conversation (CR-169 extended).** When the user points at a file in
   `.ephemeral/` and asks for it to be processed, the session's first action is the drop-zone
   question answered by the work itself: it has a destination, so it moves.
4. **Sweep report shape.** A sweep produces one audit file in `_inbox` (`YYMMDD-audit-ephemeral.md`)
   with one row per entry: age, size, proposal (MOVE / DELETE / ASK / KEEP), destination or reason,
   and an approval column. Heavy binaries move to the binary archive with per-file sha256 and a
   pointer, never into the vault.

## Not changed

- `.ephemeral/` stays exempt from never-delete. Nothing is swept automatically; deletion is still a
  decision.
- No new surface, no new schema key.

## Verification

- [H] A vault with a used file in `.ephemeral/` produces the *used but not moved* finding on the next
  `/ops check`, with the citing file named.
- [H] A session asked to process a file from `.ephemeral/` ends with the file moved, renamed, and the
  move named in its reply.
