# CR-196 — A wiki article can say it is private

| | |
|---|---|
| **Status** | **Implemented v1.99.9** (2026-12-02) |
| **Contract** | `.knowledge/wiki/*.md` front matter gains optional `private: true` |
| **Date** | 2026-12-02 |
| **Area** | `skills/insights/SKILL.md` (`synthesize`), `ecosystem.yaml` (wiki front matter) |
| **Related CRs** | CR-027 (synthesize) |

Marks: **[E]** observed · **[H]** not yet run.

---

## What happened

**[E]** A dashboard that renders the knowledge wiki decides whether an article is private from its sources: private
when at least half come from private folders. That works for articles built mostly from private material and fails
for a mixed one: an article built from 82 sources, 25 of them from a board-private folder, is shown by default. Only
the synthesis step knows what an article actually says.

## Change

1. `/insights synthesize` writes `private: true` in an article's front matter when its text draws on private
   material in a way a reader could recognise -- personal finance, family, health, board-private deliberations,
   assessments of named individuals -- regardless of the source share. Otherwise it writes nothing.
2. A person may set or remove it; synthesize never removes a `private: true` it did not write in the same run.
3. `ecosystem.yaml` declares the key with reader `dashboard`. A reader treats `private: true` as private whatever its
   own source rule says; absent means the reader's rule decides.

## Verification

- [H] A synthesize run over a corpus with a board-private cluster marks that article `private: true`; a business
  article stays unmarked.
- [H] A hand-set `private: true` survives a refresh.

---
Written by Claude Code from decisions taken 2026-12-02.
