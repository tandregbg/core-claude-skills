# ops

**Version:** 1.1.1

Unified meeting and operations processing, driven by organization config. Replaces the previous per-domain skills (`project-ops`, `bravo-ops`, `management-ops`, `marketing-ops`).

## Usage

```
/ops [meeting content]           # Process meeting into summary + updates
/ops prepare [type]              # Create pre-meeting preparation
/ops status                      # Show available configurations
/ops help                        # Show usage guide
```

## How it works

`/ops` reads config to determine behaviour. The same skill handles different organizations and meeting types:

| Context | Config source | Key behaviours |
|---------|---------------|----------------|
| Bravo veckosynk | `bravo-ops-config/bravo.yaml` | Swedish output, action propagation to ALEX.md/HANK.md, agenda management |
| Acme management | `acme-ops-config/acme.yaml` | Board Relevance, Risk Assessment, Strategic Alignment sections |
| Acme marketing | `acme-ops-config/acme.yaml` | Performance Metrics, Campaign Performance sections |
| Project dev standup | `.claude/ops-config.yaml` (project-level) | 8-section standup format, 5-file update, issue IDs |
| No config | `ops-config/base.yaml` | Summary + CHANGELOG, TWO-TIER format, match input language |

## Config resolution

1. **Project-level:** `.claude/ops-config.yaml` in the project root
2. **Folder-local** (CR-011): nearest `<folder>/_ops.yaml` walking up from CWD until vault root
3. **Vault-wide** (CR-011, optional): `<vault-root>/_config/base.yaml`
4. **Skill defaults:** `~/.claude/skills/ops-config/base.yaml`

First match wins. Vault root is detected by `_inbox/`, `_outbox/`, or `.obsidian/` markers (or `VAULT_ROOT` env). A pre-v1.16.0 config skill `~/.claude/skills/{org}-ops-config/{org}.yaml` is a fallback between steps 3 and 4, with a one-time warning; `/ops status` lists every installed one (CR-192). See `~/.claude/skills/ops-config/schema.md` for the full schema.

## Examples

### Bravo meeting

```
/ops [veckosynk transcript with Alex and Hank]
```

Produces: Swedish meeting summary, decisions propagated to BRAVO.md, actions to ALEX.md and HANK.md, agenda updated in "Nasta veckosynk" section.

### Acme management meeting

```
/ops [management meeting notes with Bob, Carol, Alex]
```

Produces: Meeting summary with Board Relevance and Strategic Alignment sections, CHANGELOG entry.

### Project standup (with project-level config)

```
/ops [standup transcript]
```

With a `.claude/ops-config.yaml` defining `summary_sections` and `update_files: [summary, changelog, readme, task_matrix, meetings_index]`, produces: 8-section standup summary, updated task-priority-matrix.md, README.md, CHANGELOG.md, and meetings/README.md.

### No config (fallback)

```
/ops [any meeting content]
```

Produces: Meeting summary using TWO-TIER format, matching input language.

### Pre-meeting preparation

```
/ops prepare standup
/ops prepare war-room
/ops prepare standup [paste team async updates here]
```

Produces: Structured preparation document with status tracking (Yesterday → Done → Today), agenda, blockers, and decisions. If async updates are provided, correlates them with yesterday's action items.

**Flow:**
```
/ops prepare standup     → creates preparation (before meeting)
[meeting happens]
/ops [transcript]        → creates summary, marks prep as superseded
```

### Generated agenda, card layout (wired projects)

Where `carry_forward` is enabled, the agenda is generated, not written:

```
python3 ~/.claude/skills/ops/build_agenda.py --dir <project>/meetings [--date YYMMDD]
```

With `carry_forward.layout: card` (CR-107, CR-114, CR-116, CR-117) it writes three files:

| File | Holds |
|---|---|
| `YYMMDD-<agenda_suffix>.md` | **The card**, talked through in this order: *Built from* (each source and its age), milestone, movement, release blockers, dependencies, decisions needed, tasks stuck past the threshold, the one-minute round with each person's items |
| `YYMMDD-agenda-details-<…>.md` | The appendix, not read out: sources block, full carried list, *probably closed*, the chat digest slot, repo detail |
| `YYMMDD-teams-<agenda_suffix>.md` | The chat post: the card in a few lines |

`build_movement.py` (called by the generator, or run on its own with `--dir`) reads the repo's issues and label
history live and writes `status/movement/YYMMDD-issue-movement.md`: the release gap per day and by area, with
three printed checks (the rebuild matches the repo now, history covers every day shown, not stale for the
agenda's date). Declared reports — in the repo (`repos[].reports`) or the vault (`vault_reports`) — are shown
with their age. Config keys: `ops-config/schema.md`, *Carry-forward card layout and movement*.

## What it configures

- **Summary structure** -- custom sections or TWO-TIER default
- **Files to update** -- summary only, or up to 5 files
- **Action propagation** -- decisions and actions to external files
- **Agenda management** -- clear handled items, add follow-ups
- **Domain additions** -- org-specific sections (board relevance, metrics, etc.)
- **Language** -- English, Swedish, match input, or per CLAUDE.md policy
- **Status terminology** -- domain-specific status terms and issue ID format
- **Team** -- participant recognition and owner assignment

## Setting up for project standups

To use `/ops` for development standups (replacing `/project-ops`), add a `.claude/ops-config.yaml` to the project root:

```yaml
summary_sections:
  - name: Completed
    type: table
    columns: [Item, Owner, Notes]
    trigger: always
  - name: In Progress
    type: table
    columns: [Item, Owner, Status]
    trigger: always
  - name: Key Technical Updates
    type: subsections
    trigger: if_mentioned
  - name: Issues Discovered
    type: subsections
    trigger: if_mentioned
  - name: Decisions Made
    type: table
    columns: [Decision, Rationale]
    trigger: if_mentioned
  - name: Action Items
    type: table
    columns: [Action, Owner, Priority, Due]
    trigger: always
  - name: Version Status
    type: table
    columns: [Version, Platform, Status, Notes]
    trigger: if_mentioned
  - name: Status Summary
    type: table
    columns: [Component, Status, Notes]
    trigger: if_relevant

status_terminology:
  work_status: [VERIFIED, DISPLAYED, NOT_TESTED, ISSUE, PARTIAL]
  resolution_status: [FIXED, IMPROVED, WORKING, BLOCKED, DEFERRED]

issue_id_format: "[SEVERITY]-[YYMMDD]-[###]"

workflows:
  update_files:
    - summary
    - changelog
    - readme
    - task_matrix
    - meetings_index
```

---

## Changelog

### v1.1.1 (2026-03-12)

**Added:**
- ATTACHMENTS AND MEDIA section: guidance for handling PDFs, presentations, and binary files referenced in meetings
  - Detection: look for mentions of "presentation", "slides", "PDF", "deck" in transcript
  - Placement: `.attachments/` within project folder
  - Naming: `YYMMDD-description.ext`
  - Linking: "Related:" section in meeting summaries
  - Workflow: ask user for location, suggest moving to `.attachments/`

### v1.1.0 (2026-03-11)

**Added:**
- `prepare` subcommand for pre-meeting preparation documents
- Status tracking format: Yesterday → Done → Today per person
- Async update parsing: incorporate pre-submitted team updates
- Template variations for standup, war-room, weekly meetings
- Automatic correlation of reported updates with previous action items

**Changed:**
- Updated `help` subcommand to include prepare
- Updated "WHEN TO USE" section with prepare flow diagram

### v1.0.0

Initial unified ops skill, replacing per-domain skills.
