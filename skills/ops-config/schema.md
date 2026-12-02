# Configuration Schema v1.8

## Overview

This document defines the YAML schema for ops-config files.

**Related schemas:**
- [Contact Metadata Schema](contact-meta-schema.md) - `_meta.yaml` for contact folders

---

## Root Properties

```yaml
schema_version: "1.8"           # Optional: the schema this file was written against; nothing reads it (schemas.ops_config in ecosystem.yaml is the contract)
organization: string            # Required: Organization name
profile: string                 # Optional (CR-123, v1.5): meeting (default) | podcast
company:                        # Optional (CR-125, v1.6): the company profile, read by /company
  level: basic                    #   public | basic | standard | complete
  language: en
  max_age_days: 365             #   a facet older than this is reported stale
  template: null                #   path or address of an optional private question set; null = plain skeleton
  level_map: {}                 #   profile level -> the question set's own level name (no default is shipped)
  level_order: []               #   the question set's own level names, lowest first (no default is shipped)
  services: {}                  #   references to keys only, never values
profiles:                       # Optional (CR-123, v1.5): per-key overrides of a profile
  <name>: object
themes:                         # Optional (CR-124, v1.5): the themes registry
  enabled: bool                 #   default false
language: enum                  # Required: Output language
swedish_chars: enum             # Optional: Swedish character enforcement (strict)
language_inheritance:           # Optional (CR-007): Sub-tree inheritance rules
  enabled: bool
  apply_swedish_chars_strict_to: [glob]
  override_via: string
privacy_defaults:              # Optional (CR-009): Contact classification defaults
  family: [glob]               # Folder patterns that default to family classification
  personal: [glob]             # Folder patterns that default to personal classification
  professional: glob           # Fallback (default: "**")
```

### Language Options

| Value | Behavior |
|-------|----------|
| `english` | Always output in English |
| `swedish` | Always output in Swedish |
| `input` | Match input transcript language |
| `per_claude_md` | Follow the project CLAUDE.md LANGUAGE POLICY for per-file-type rules |

### Swedish Character Enforcement

Optional. Controls enforcement of correct Swedish characters (å, ä, ö).

```yaml
swedish_chars: enum               # Optional: Swedish character policy
```

| Value | Behavior |
|-------|----------|
| `strict` | ALL Swedish text MUST use å, ä, ö -- never substitute with a, o. Applies to all output regardless of `language` setting. |
| (not set) | No enforcement beyond normal language rules |

When `strict`, common mistakes to catch:
- "pagaende" -> "pågående", "foretag" -> "företag", "fran" -> "från"
- "fore" -> "före", "nasta" -> "nästa", "behovs" -> "behövs"
- "anvandning" -> "användning", "mote" -> "möte", "losning" -> "lösning"
- "manader" -> "månader", "forberedelse" -> "förberedelse", "karnteam" -> "kärnteam"

The full substitution list lives in `swedish_substitutions.yaml` and is consumed by `/ops normalize` and the `/insights` pre-write validator.

### Language Inheritance (CR-007)

Optional. Controls whether sub-trees without their own CLAUDE.md inherit `swedish_chars: strict` from base.

```yaml
language_inheritance:
  enabled: bool                  # Default: true in base
  apply_swedish_chars_strict_to: # Glob patterns
    - "_projects/**"
    - "_contacts/**"
    - "_private/**"
    - "_inbox/**"
  override_via: string           # Documentation: how to override per folder
```

**Resolution order for `swedish_chars` at write time:**

1. Folder has its own `CLAUDE.md` with explicit `swedish_chars` → use that
2. Folder is under an ops-aligned venture (e.g., `acme/`, `delta/`, `echo/`) → use that venture's config
3. Folder matches an `apply_swedish_chars_strict_to` glob → **inherit `strict` from base**
4. Else → use base default (which is `strict` since CR-007)

This means a sub-tree like `_projects/bravo-project/` automatically inherits strict mode without requiring its own CLAUDE.md.

---

## Profiles (CR-123, v1.5)

A **profile** is a bundle of defaults declared in `base.yaml` `profiles:`. A project selects one with
one line and may override any of its keys in its own config. Resolved, nearest first, by
`skills/ops-config/profiles.py <folder>` (which every script uses):

```yaml
profile: podcast              # missing -> meeting; unknown -> meeting + a /ops check finding
profiles:
  podcast:
    consensus_threshold: 4    # nearest override wins, key by key
```

| Key | `meeting` (default) | `podcast` | Read by |
|---|---|---|---|
| `unit` | `meeting` | `episode` | `/ops`, `/transcript`, Marvin (list label) |
| `summary_folder` | `meetings/` | `episodes/` | `/ops`, `/transcript`, Marvin (activity) |
| `index_key` | `meetings_index` | `episode_index` (alias, same behaviour) | `/ops` Step 5 |
| `follow_up` | `action_items` | `announcements` (Follow-up, no owners, no tasks) | `/transcript`, `/ops` |
| `insight_types` | `content` | `podcast` (`ecosystem.yaml` `insight_types`) | Step 3.5, Marvin |
| `promotable_types` | decision, preference, learning, pattern | claim, practice, tool_tip, prediction | `promotion_candidates.py` |
| `promotes_to` | `rule` (loaded) | `consensus` (never loaded) | `/insights compile` |
| `count_by` | `date` (CR-098) | `unit` | `promotion_candidates.py` |
| `voices` | none | host, guest, both | Step 3.5 |
| `owner_voice` | none | `host` (never counts as independent) | `promotion_candidates.py` |
| `consensus_threshold` | none | 3 | `promotion_candidates.py` |
| `task_kinds` | none | episode_idea, guest_lead, housekeeping, publication | `/tasks`, `/ops check` |

Display words are not profile keys: they come from `strings` (`transcript.follow_up`,
`transcript.themes`, `transcript.originally_published`, `units.recent_<unit>`, `meeting_types.episode`).

## Themes (CR-124, v1.5)

```yaml
themes:
  enabled: true               # default false: no Themes line, no registry, no theme checks
```

With `enabled: true` the project keeps `<project>/_themes.yaml` (see `skills/ops/themes.py` for its
schema), each summary carries a `Themes:` line and each insight a `themes` list; `/ops check` reports
disagreements between the three. Available under every profile.

## Team Structure

```yaml
team:
  - name: string                # Required: Person's name (canonical spelling)
    role: string                # Required: Role/title
    aliases: [string]           # Optional: Name variations for transcript matching
    areas: [string]             # Required: Responsibility areas
```

### Example

```yaml
team:
  - name: Bob
    role: CEO
    aliases: [Bob L, BL]
    areas: [strategy, board, finance, marketing, content]
  - name: Carol
    role: COO
    aliases: [Carol K, CK]
    areas: [operations, india-team, development, infrastructure]
```

### People Roster (CR-017)

Optional. Canonical-name roster for recurring persons who are neither in `team[]` nor have a `_contacts/` folder -- colleagues-of-counterparts, remote team members, recurring third parties. This is exactly the long tail ASR garbles most, and the roster is what the CR-017 committed-spelling consistency check resolves against.

```yaml
people:
  - canonical: string           # Required: the one true spelling
    aliases: [string]           # Optional: known ASR variants and nicknames
    role: string                # Optional: disambiguation context
    track: string               # Optional (CR-084): default track for the round
    adjacent: bool              # Optional: belongs to the project, not to the round
    areas: [string]             # Optional: what this person works on
    pronouns: he|she|they       # Optional (CR-143): what generated and staged text must use
    canonical_short: string     # Optional (CR-143): the short form the notes must write
    away: [date | range]        # Optional (CR-156): days this person is away, so the presence check does
                                # not report them. 261021, 2026-10-21, 2026-10-26..2026-10-30 leave, or
                                # {from:, to:, reason:} -- the shapes `skip_dates` takes
    github: login | [login]     # Optional (CR-155): the tracker login(s) that are this person; without it
                                # a login starting with the name or an alias (3+ letters) is read as theirs
```

**`pronouns:` and `canonical_short:` (CR-143).** A team member's name was also a common female name
when shortened, and the member is male. The roster carried the full name, the aliases and a note; an
assistant wrote the short form and the wrong pronoun in two separate drafts, once in each of two
sessions, after the roster and its own notes had both said otherwise. Two incidents in about ten days,
both caught by the operator, none by a check.

- `pronouns:` is one of `he`, `she`, `they`. **Absent means `they`** -- and so does any other value,
  which `/ops <series> --check` reports rather than guessing at. A pronoun is never inferred from a
  name, for anyone listed or unlisted: that inference is the defect.
- `canonical_short:` is the short spelling a summary must use where the ordinary one reads as somebody
  else (`Dee O` rather than `Dee`). Any other short form of the same entry -- the first word of the
  declared name or of an alias -- is then a finding, reported with the canonical one.
- `/ops check`'s `pronouns` finding and the `/outbox` staging gate (`resolved.py --validate`, CR-132)
  both read these, through one reader, so a draft cannot pass the gate and then be a finding.
  **`they`/`them`/`their` is never a finding** in either direction: it is the plural, it is the default
  for anyone unlisted, and it is correct for anyone declaring it. Nor is a gendered pronoun on a line
  naming two declared people -- the subject is plural. A lint that fired on ordinary prose about a team
  would be switched off, and then it would check nothing.

**`track` versus `areas`, because they were once confused.** A **track** is the axis the round runs
along — one per person, stated first, the same handful of values across the team. An **area** is what
somebody works on, and a person can have several. Filling a round's track column from `areas` puts the
wrong thing in a column the project asks for first; the agenda reads the previous note for the track
before falling back to this default, and never reads `areas` for it.

**`adjacent: true`** keeps a name available for resolution while taking its row out of the round. A
permanently empty row trains a room to skip rows, and the round is the one place that must be read in
full.

Example:

```yaml
people:
  - canonical: "Ravi"
    aliases: [Robi, Ravee]
    role: "engineer, remote team"
  - canonical: "Priya"
    aliases: [Prija]
```

Recurring `edge_case` flags for the same unresolved name are the signal to add it here. Folder-local `_ops.yaml` may extend the org roster (merged, folder wins on conflict).

### `external_systems.transcripts:` -- the store a session's recording lands in (CR-087)

```yaml
external_systems:
  transcripts:
    store: string               # the transcript store's name
    match: [string]             # how a recording is recognised as belonging to THIS series
    archive: string             # optional: folder an archiver writes, read by build_agenda.py
    prefer: named-speakers | longest   # optional (CR-145). Default: longest
    connected: boolean          # optional (CR-145). true = the close-out step can read
                                #   the store itself; requires `store:`
```

Optional. Where absent, the brief prints `transcripts: NOT DECLARED` and everything behaves as
before -- the CR-084 rule that a missing source announces itself rather than reading as an empty one.

**`match` is what makes this safe.** Not every recording is a session of this series; an unmatched
recording is not reported at all. Without it, a store holding every meeting an operator records
would make the check noise.

**A recording counts when it is NEWER than the newest note.** That is the whole condition: a session
happened and left no note, so the next agenda would be built from a note that predates it -- silently
skipping a session, re-raising what it closed and carrying none of what it opened.

**Nothing in this contract fetches.** A script reads a declared `archive:` or is told by its caller;
it never reaches a store. The offline guarantee -- an agenda generates with no credential and no
connectivity -- is the property that would be lost, and it is worth more than the convenience.

**`prefer:` says which of two recordings of one meeting is the source (CR-145).** Two captures of
one session is the normal case -- one per capturing tool, differing in length and in whether speakers
are named. Measured, nothing in the config said which was the source, so the assistant chose one and
mentioned the other in a header: a defensible, undeclared choice that the next run could make
differently with nothing noticing. `named-speakers` prefers the capture whose declared variant
resolves speakers to names, then the longest among those -- a variant is matched on whole tokens
(`named-speakers`, `named speakers`, `speaker-names`), so `unnamed-speakers` and `not-named-speakers`
say what they say; `longest` is the default and the reading of
an unknown value, which is also reported as a finding. **The one not used is LISTED, never dropped**
-- marked *not used* in the agenda details, because a recording absent from the output is
indistinguishable from one that never existed.

**`connected: true` says the close-out step can read the store itself (CR-145).** The CR-140
pre-flight then reports the recording source as *checked* rather than *not checked*: a project whose
close-out pulls the transcript directly otherwise read as "nobody looked" every morning, at a source
somebody does look at, which is how a row stops being read. **Whether a project declares it stays the
operator's decision and is never inferred** -- a store's name says nothing about whether anything can
reach it. It requires a `store:`, and the row stays outside the states that fail the check, because
this contract still never fetches. The flag is read in the spellings YAML permits -- `true`, a quoted
`"true"`, `yes`, `on`, `1`, and their negatives -- and a value that is neither a yes nor a no is
reported as a finding rather than read as a quiet no.

### `registry:` -- where a new project must appear (CR-086)

```yaml
registry:
  projects:
    - path: string              # the register file, relative to this config's folder
      section: string           # the table heading to write under
      mode: propose | write     # propose (default for hand-written) | write (generated)
  structure_docs: [string]      # files whose folder tree lists projects
```

**Declared at both layers and merged by the config chain.** A vault may hold a cross-venture
portfolio at its root and a per-organisation index inside each organisation; a new project appears in
every register the chain resolves. An organisation that declares none is not misconfigured -- it has
one register, which is the common shape early on. **A vault that declares no register at all skips
registration silently.**

**`mode: propose`** shows the row and writes on confirmation. It is the default for a hand-written
register because such a register carries judgement -- a role, a sponsor, a mode of engagement -- that
a skill cannot know. The skill fills what it knows (name, venture, type, status) and leaves the
judgement columns as marked placeholders. **`mode: write`** is for generated indexes, which carry no
judgement.

**Registration is idempotent.** If a row already exists, verify the link and do nothing else: two
sessions creating the same project must be harmless, not merely unlikely.

### Name Resolution

When matching participant names from transcripts:

1. **People roster (CR-017)**: Match against `people[].canonical` and `people[].aliases`
2. **Internal team**: Match against `team[].name` and `team[].aliases`
3. **External contacts**: Match against `_contacts/*/_meta.yaml` (see [Contact Metadata Schema](contact-meta-schema.md))
4. **Fallback**: Title-case folder name

Matching is case-insensitive with Swedish character folding ("Andre" matches "André"). Beyond configured names, the CR-017 consistency check also matches draft names against spellings previously committed in the target folder (recent files + CHANGELOG) -- precedent wins over a new unmatched variant.

---

## Responsibility Matrix

Optional. Maps areas to owner hierarchy.

```yaml
responsibility_matrix:
  area_name:
    primary: string             # Primary owner
    secondary: string           # Secondary owner
    support: string             # Support role
```

### Example

```yaml
responsibility_matrix:
  budget:
    primary: Bob
    secondary: Carol
    support: Alex
  ai_strategy:
    primary: Alex
    secondary: Bob
    support: Carol
```

---

## Terminology

Optional. Domain-specific terms and definitions.

```yaml
terminology:
  - term: string                # The term
    definition: string          # What it means
```

### Example

```yaml
terminology:
  - term: Board
    definition: Acme board of directors
  - term: India team
    definition: Development resources in India
  - term: MCC
    definition: Manager Account (Google Ads)
```

---

## Workflows

Configures which files to update and how.

```yaml
workflows:
  update_files:                 # List of files to update
    - summary                   # Always: Meeting summary
    - changelog                 # Optional: CHANGELOG.md
    - readme                    # Optional: README.md status
    - task_yaml                 # Optional: per-folder _tasks.yaml (v2)
    - meetings_index            # Optional: meetings/README.md
```

### Action Propagation

Optional. Enables propagating actions to external files.

```yaml
workflows:
  action_propagation:
    enabled: boolean
    targets:
      decisions: path           # Where to log decisions
      actions_by_person:        # Per-person action files
        person_name: path
```

### Agenda Management

Optional. Enables post-meeting agenda updates (clearing handled items, adding new ones, updating date).

```yaml
workflows:
  agenda_management:
    enabled: boolean           # Whether to manage agenda after meetings
    file: string               # Path to file containing the agenda section
    section: string            # Section heading to manage (e.g. "Nästa veckosynk")
```

### Post-Processing

Optional. Enables additional processing steps after meeting summary and file updates are complete. Both options default to disabled for backward compatibility.

```yaml
workflows:
  post_processing:
    task_import:
      enabled: boolean           # Offer to import action items to _tasks.yaml
      task_file: string          # Path to _tasks.yaml (default: vault parent)
```

#### Carry-forward card layout and movement (CR-107)

```yaml
milestone:                         # project-wide, beside `tracks:`
  name: string                     # what the next milestone is
  date: YYYY-MM-DD                 # optional; absent = "date not set"
  set_on: YYYY-MM-DD               # optional (CR-127): when this date was set
  decide_by: YYYY-MM-DD            # optional; when the date itself must be decided
  criteria: string                 # optional; where the exit criteria live
  kind: demo | release | review    # optional (CR-121); see `milestones[].kind` below
  history:                         # optional (CR-127); newest last, append only
    - date: YYYY-MM-DD             # the target that was in force
      set_on: YYYY-MM-DD
      reason: string
      source: string               # file or decision the move came from
milestones:                        # optional (CR-149); the list, when one date is not enough
  - name: string                   # what this milestone is
    date: YYYY-MM-DD               # optional; absent = "date not set"
    state: confirmed | proposed | target | done   # default proposed
    source: string                 # a decision id, a plan section, a named confirmer
    set_on: YYYY-MM-DD             # when this date was set
    decide_by: YYYY-MM-DD          # optional, as above
    criteria: string               # optional, as above
    kind: demo | release | review  # optional (CR-121); default none. With `demo` AND this
                                   # entry's date == the generated day, a Demo section sits
                                   # directly under the milestone and the lead becomes the
                                   # demo one. Any other day or kind changes nothing.
    history: [...]                 # optional, same shape as above (CR-127)
workflows:
  post_processing:
    carry_forward:
      layout: card                 # card | list | compact (default list: unchanged behaviour)
                                   # compact (CR-148, CR-155): four outputs -- a plain-text post,
                                   # a milestones-blockers-and-round agenda, a facilitator
                                   # document, the details file unchanged. An unknown value
                                   # reads as list.
      card:                        # optional (CR-121); only read in card or compact layout
        release_blockers: false    # default true; false drops the Release blockers section
                                   # and the word release from the lead. Carried [blocker]
                                   # lines still render, under Blockers. The repo-label
                                   # table is unaffected -- that is the repo's definition.
                                   # On layout: compact (CR-155) it governs the heading and
                                   # the lead of the agenda and the post alike.
      playbook:                    # optional (CR-154): the team's page about the meeting
        path: how-the-daily-works.md      # relative to the project; a `Reviewed: YYYY-MM-DD` line dates it
        decisions: decisions.md           # default decisions.md: table rows `| <id> | YYYY-MM-DD | ...`
        stale_after: 8                    # default 8; more decisions than this since the review -> one line in `check`
      compact:                     # optional (CR-148); only read in compact layout
        max_words: 150             # default 150, and 0 means 0 (always warn), not unset.
                                   # A ceiling that HOLDS: over it the generator warns
                                   # and names the longest part, and the blocker list
                                   # keeps as many whole lines as fit, closing with one
                                   # counted "and N more, in <agenda>" line. Milestones
                                   # and the ask are never what gives way.
        facilitator_suffix: string # default derived from agenda_suffix, as the details
                                   # file is: agenda-x -> agenda-facilitator-x
        facilitator_dependencies: false   # CR-155: default false. True adds the dependencies
                                   # table (read against the data) to the facilitator
                                   # document; the room raises dependencies itself.
      movement:                    # optional; used when a repo declares labels
        out: status/movement       # relative to the project root
        days: 14
        note: string               # optional line under the movement block
external_systems:
  repos:
    - url: github.com/org/repo
      labels:                      # enables the movement block
        priority: [blocker, critical, medium]   # highest first
        gap: [blocker, critical]                # what counts as the release gap
        awaiting_test: "status: Fixed"
        blocked: "status: Blocked on backend"   # optional
        answered: answered-waiting-on-jira      # optional
        area_prefix: "area:"
      reports:                     # optional: status sources the card and details file show with their age
        - name: Status report
          current: docs/status/STATUS.md            # CR-114: the stable path that IS the status
          owner: Bob                                # CR-114: summarises it in their round minute
          dir: docs/investigations                  # optional: the dated history series
          pattern: '^\d{4}-\d{2}-\d{2}-status-report\.md$'
```

```yaml
external_systems:
  vault_reports:                   # CR-116: report series kept in the vault, read locally
    - name: Board status
      dir: ../../meetings/board/status        # relative to the project root, or found walking up
      pattern: '^\d{6}[a-z]?-board-status\.md$'
      current: status.md                      # optional
      owner: Ann                              # optional
```

**`current:` is the source; a dated series is history (CR-114).** A file per day leaves no answer when
today's is missing. With only `pattern:`, the details file reports the series as *no stable current path*.

The movement block is read live from the repo (`gh`), best effort, and carries three printed checks:
the rebuilt state equals the repo's current state, every day shown is covered by event history, and
the agenda's date equals the day it was read (else **STALE**).

#### Definitions: standards and project terms (CR-118)

```yaml
# org config (e.g. <org>/_ops.yaml)
standards: ops/_standards        # folder of company standards; README.md is the index
# project config, beside carry_forward
definitions: taxonomy.md         # the project's own terms, each marked local or proposed upward
```

`/ops orient` prints *Definitions*: the standards path, and the project file with its counts (local, proposed
upward, without a status). Only tables with a *Status* column are counted.

#### The owner-only metrics document (CR-150)

```yaml
# project config, project-wide (beside `tracks:` and `milestone:`)
metrics_document: status/metrics.md   # optional; the ONE place work counted per person may live
```

Counts of work per person -- issues or tickets closed, pull requests, commits, lines -- belong here and
nowhere else. The reasons are the rule: the numbers mislead (lines reward volume, closures reward splitting
one job into three, and part of the code is written in agent sessions), and the person leading the meeting is
often one of the people counted.

What the declaration does, and all it does:

- it **exempts this path** from `/ops check`'s `persons` finding, which flags a team-facing file holding a
  table whose rows are people and whose columns are counts, or a line pairing a person with a count of that
  work. A path nobody declared is a file the team can open, whatever it is called;
- the generator **never writes to it** and **never links it** from a team-facing file. Declaring it does not
  make the agenda produce anything;
- a declared path that does not exist is a config finding: a stale declaration exempts nothing, and the
  figures then have no declared home at all.

**A name beside an item is not a count against a name.** An owner, an assignee, a *Shown by* is accountability
for a task and is most of what an agenda is; the appendix lists the author of every moved issue and pull
request for traceability, with no count per author. Collecting the metrics is out of scope here: how a
project measures, from which sources, over which windows, is its own method and lives in this document.

**The finding needs a `people:` roster**, because the subject of a count is resolved against it -- a declared
name or alias, nearest declaration winning. The shape of a name is also the shape of every team, area and
grand total a standup writes, so a check reading the shape would report `Mobile: 7 PRs merged` and
`Total: 40 PRs merged` as work counted per person, which is the opposite answer: counts per area are what a
standup is for. A project with no roster gets no `persons` findings at all, and `/ops <series> --check` says
so once.

#### Task Import

When `task_import.enabled` is true, action items from the meeting summary are extracted and matched against the task file. New items are offered for import; existing tasks mentioned in the meeting are updated.

#### Dashboard Refresh (retired)

`/daily-dashboard` left the suite in v1.79.0 (CR-089). Since v1.81.0 the key `dashboard_refresh` is ignored; `/ops status` reports it as an unknown key.

### Task Ledger (CR-040)

Optional. Declares where the work a folder coordinates is actually tracked. Absent = `local`, which is
exactly today's behaviour, so existing configs are unaffected.

```yaml
workflows:
  task_ledger:
    mode: enum                     # local (default) | external | none
    system: string                 # Required when external: name of the system of record
    pointer: string                # Required when external: path or URL
    reference_field: enum          # cr_id | jira_key | url (how an item is cited)
```

| `mode` | When to use |
|--------|-------------|
| `local` | The folder owns its work and tracks it in `_tasks.yaml`. The default |
| `external` | The folder **coordinates** work that is tracked elsewhere -- typically a project that shadows a codebase with its own change-request registry or issue tracker. The local ledger would be a second truth with the same owners |
| `none` | Small or short-lived folders where the summaries are enough |

`external` changes `/ops` behaviour: no `_tasks.yaml` is created, no ancestor is walked to, and
implementation items are recorded by reference. Full rules in ops-base, *Task-ledger resolution*.

**Declare it rather than relying on silence.** An undeclared missing ledger is indistinguishable from
a neglected one -- which is the thing the sweep's ledger-rot check exists to catch.

### Evolution

Optional. Controls the skill evolution feedback loop -- whether skills capture execution feedback and whether compiled proposals are auto-applied.

```yaml
workflows:
  knowledge_extraction:
    evolution:
      enabled: boolean                 # Master switch for execution feedback capture
      auto_apply: boolean              # true = proposals applied to SKILL.md automatically
      compile_threshold: integer       # Minimum occurrences before pattern is compiled (default: 3)
      propose_threshold: integer       # Minimum occurrences before proposal is generated (default: 5)
      demote_on_contradiction: boolean # CR-013: rule -> hypothesis on `correction` (default: true)
      promotion_review: string         # CR-100: optional | required (default: optional)
      insight_topic_tags: [string]     # CR-100: tags that name subject areas (default: [])
```

| Field | Default | Description |
|-------|---------|-------------|
| `enabled` | `true` | When true, skills capture execution feedback (edge cases, corrections) to `_insights.yaml` |
| `auto_apply` | `false` | When true, `/insights propose` applies changes to SKILL.md automatically. When false, proposals require manual review |
| `compile_threshold` | `3` | (1) An edge case must appear this many times before `/insights compile` creates a `skill_pattern`. (2) CR-013: also the threshold for promoting a `hypothesis` to a `rule`. |
| `propose_threshold` | `5` | A pattern must appear this many times before `/insights propose` generates a SKILL.md diff |
| `demote_on_contradiction` | `true` | CR-013: when true, `/insights compile` demotes a `rule` back to `hypothesis` when a newer `correction` entry contradicts it |
| `promotion_review` | `optional` | CR-100: `optional` -- compile judges groups itself and honours any recorded review (`promotion_review` on an entry). `required` -- only groups a person approved are promoted; the rest are reported `awaiting review`. For vaults where the rule layer should change only by a person's decision |
| `insight_topic_tags` | `[]` | CR-100: tags known to name subject areas rather than properties of a claim (`seo`, `payments`). `promotion_candidates.py` marks them in each group's shared tags. Empty means no marking: whether a tag is a topic stays a judgement |

#### Execution feedback types

These types extend the standard insight types when `evolution.enabled` is true:

| Type | Captures | Written by |
|------|----------|------------|
| `edge_case` | Unexpected input or ambiguity the skill handled | `/ops`, `/transcript` (silent) |
| `correction` | User corrected or overrode skill output | `/ops`, `/transcript` (silent) |
| `skill_pattern` | Recurring execution observation | `/insights compile` |

Execution feedback entries include a `source.skill` field to distinguish them from content-derived insights:

```yaml
- id: 14
  type: edge_case
  date: 260404
  summary: "Ambiguous participant name matched two contacts"
  detail: "User disambiguated between two contacts with same first name"
  source:
    file: "260404-samtal-Alex-David.md"
    skill: transcript
    step: "1.5"
  tags: [name-resolution, disambiguation]
  status: active
```

---

### Knowledge Synthesis (CR-027)

Optional. Controls `/insights synthesize` — the wiki layer rendered from the insights corpus.

```yaml
workflows:
  knowledge_synthesis:
    enabled: true               # master switch
    article_threshold: 5        # min insights in a topic cluster to warrant an article
    wiki_path: ".knowledge/wiki"  # vault-relative article location
```

Articles are topic-named living documents with `sources:`/`updated:`/`related:` frontmatter and Obsidian wikilinks; `<vault>/.knowledge/INDEX.md` is the auto-maintained master index sessions read first when answering knowledge questions (no RAG). Articles containing `<!-- human-edited -->` are never auto-updated.

### Sweep (CR-023)

Optional. Configuration for `/ops check` extras beyond its built-in checks.

```yaml
workflows:
  sweep:
    alignment_check:
      command: string   # shell command producing [OK]/[DRIFT]/[SKIP] verdict lines
    privacy_scan:
      command: string   # CR-029: whole-repo privacy watcher, same verdict-line contract
    links:                     # CR-137: what the link check reads
      scope: all|dated|regex   # default `all` (every .md). `dated` = the pre-CR-137 set
                               # (YYMMDD-*, README, CHANGELOG); a regex names your own
    structure_exemptions:      # CR-025: deliberate exceptions to single-inbox/outbox
      - path: string           # vault-relative directory path
        reason: string         # why the exception exists (include decision date)
```

When `alignment_check.command` is set, sweep check 8 runs it read-only and
reports each `[DRIFT]` component (expected vs actual version) and each
`[SKIP]` as *unverified*. Absent → the check is skipped silently; this is
maintainer tooling for the machine that owns a skill-ecosystem contract,
not for consumer vaults. The command owns the component list and version
rules; sweep is only the scheduled reader.

`links.scope` (CR-137) decides which files the link check reads. The default `all` is a
widening: the previous set was dated files, `README.md` and `CHANGELOG.md`, which on one
vault skipped 53% of a folder tree -- every standards document, every rolling plan, every
manifest. The pattern selected files born with a date and skipped the ones that are
maintained, which is backwards for links. Declare `dated` to keep the old behaviour.

`structure_exemptions` (CR-025) lists directories that are allowed to match
the stray-inbox/outbox fuzzy pattern (sweep check 9 and the `/ops status`
vault-health step). Exempt paths are reported as a one-line
`(exempt: <path> -- <reason>)` note instead of a finding -- the decision is
recorded once and respected, never re-litigated silently.

---

### Verticals

Optional. Living documents that aggregate insights across multiple meetings on a single strategic topic. Unlike meeting summaries (point-in-time), verticals are topic-longitudinal -- updated whenever their topic comes up in any meeting.

```yaml
workflows:
  verticals:
    - path: string               # Path relative to venture root
      name: string               # Human-readable name (used in suggestions)
      topics: [string]           # Keywords that trigger a check
      trigger: enum              # if_mentioned, always
```

| Field | Required | Description |
|-------|----------|-------------|
| `path` | Yes | Path to the vertical document, relative to venture root |
| `name` | Yes | Display name for the vertical (shown in post-processing suggestions) |
| `topics` | Yes | List of keywords/phrases matched against meeting content (case-insensitive) |
| `trigger` | Yes | `if_mentioned` = check when topic keywords appear; `always` = check after every meeting |

When triggered after meeting processing (Step 9.5 in /ops), the system suggests which verticals may need updating based on topic matches. The user decides whether to update.

#### Example

```yaml
workflows:
  verticals:
    - path: ops/management/voice-lake-vertikal.md
      name: Voice Lake
      topics: [voice lake, voicelake, call summaries]
      trigger: if_mentioned
    - path: ops/management/insikter-ai-utvecklingsorganisation.md
      name: AI i utvecklingsorganisationen
      topics: [utvecklingshastighet, ai-metodik, kunskapsbas, development speed]
      trigger: if_mentioned
```

### Rolling Plans (CR-014)

Optional. Living, shareable per-axis planning documents that aggregate state across a recurring 1-on-1 relationship -- "what's on now / next / later, and who owns what" for the orthogonal workstream that partner owns. They are the **participant-keyed** counterpart to verticals (topic-keyed): a vertical is topic-longitudinal, a rolling plan is relationship/axis-longitudinal.

```yaml
workflows:
  rolling_plans:
    - path: string               # Path to the rolling-plan doc, relative to venture root
      axis: string               # One-line description of the workstream (used in cross-links/reports)
      participants: [string]     # Trigger set; names/aliases resolved via team[] + _contacts
      language: enum             # Optional; english/swedish/input/per_claude_md (default: org language)
      status: enum               # Optional; active (default), placeholder, archived
      trigger: enum              # Optional; on_participant_match (default and only value)
```

| Field | Required | Description |
|-------|----------|-------------|
| `path` | Yes | Path to the rolling-plan document, relative to venture root |
| `axis` | Yes | One-line workstream description; rendered in the "Sister documents" cross-link block and `/ops status` |
| `participants` | Yes | Names/aliases that trigger an update offer; resolved with the standard name-resolution algorithm |
| `language` | No | Output language for the doc (default: org `language`) |
| `status` | No | `active` (default), `placeholder` (lean seed), or `archived` (skipped by the trigger) |
| `trigger` | No | `on_participant_match` -- fires when a processed meeting's participants intersect `participants` |

After meeting processing (Step 9 in /ops), when a processed meeting's participants match a plan's `participants`, the system suggests updating that plan (move completed rows into the summary, add new NOW items, reflect decisions). The user decides. Missing target files are offered a scaffold from `ops-config/templates/rolling-plan.md` (or the org's `templates.rolling_plan`). Golden rule: **one item = one owner = one doc** -- rows belonging to another axis are linked, not copied.

#### Example

```yaml
workflows:
  rolling_plans:
    - path: meetings/management/Bob/rolling-plan-Alex-Bob.md
      axis: website / sign-up / data / go-to-market
      participants: [Bob]
      language: english
      status: active
    - path: meetings/management/Carol/rolling-plan-Alex-Carol.md
      axis: customer success / churn / affiliate
      participants: [Carol]
      status: placeholder
```

### Example

```yaml
workflows:
  update_files:
    - summary
    - changelog

  action_propagation:
    enabled: true
    targets:
      decisions: operations/styrning/BRAVO.md
      actions_by_person:
        Alex: operations/styrning/alex/ALEX.md
        Hank: operations/styrning/hank/HANK.md

  agenda_management:
    enabled: true
    file: operations/styrning/BRAVO.md
    section: "Nästa veckosynk"

  post_processing:
    task_import:
      enabled: true
```

---

## Meeting Types

Optional. Configures per-meeting-type behavior for `/ops prepare`. Top-level config block (sibling to `workflows`).

```yaml
meeting_types:
  <type-name>:
    preparation_mode: single | dual   # Default: single
    facilitator: string                # Optional: facilitator name (informational)
    notes: string                      # Optional: free-text note
```

| Field | Required | Description |
|-------|----------|-------------|
| `preparation_mode` | No | `single` (default) = one preparation file. `dual` = two files (`facilitator` private + `agenda` visible). Use `dual` for group meetings where the facilitator needs private notes (deflection strategies, time-boxing, sensitive probes, policy reminders) that must NOT appear in the shareable document |
| `facilitator` | No | Informational only -- which person typically facilitates this meeting type |
| `notes` | No | Free-text comment for the org's own reference |

The `<type-name>` is the same string passed as the `type` argument to `/ops prepare <type>`. If a meeting type is not listed in `meeting_types`, defaults apply (`preparation_mode: single`).

### Example

```yaml
meeting_types:
  coreteam_weekly:
    preparation_mode: dual
    facilitator: Alex
    notes: |
      Group meeting where the facilitator needs to track deflection strategies
      (Voice Lake redirects, personnel-policy reminders) that should not be
      visible to all attendees.

  mobile_standup:
    preparation_mode: single
    facilitator: Carol

  bob_ravi_1on1:
    preparation_mode: single
```


---

## Meetings (CR-179, v1.8)

Optional. **When a recurring meeting happens, and what may run around it with nobody there.**
Top-level, beside `meeting_types`. Read by `/ops orient` for the next session, by an unattended
`/ops prepare` or `/ops process` for permission, and by an external scheduler for the times.

```yaml
meetings:
  - type: standup                     # a key in meeting_types; names the preparation mode
    days: [mon, thu]                  # mon..sun or full names, or: weekdays, daily
    time: "08:30"
    timezone: Europe/Stockholm        # optional; the machine's own zone when absent
    duration: 30m                     # default 30m
    prepare_lead: 45m                 # default 45m; the preparation starts here, ready 15m later
    transcript_wait: 4h               # default 4h after the end
    unattended: [prepare, process]    # what may run with nobody there; absent = nothing
    apply_ledgers: false              # default false; see /ops apply
```

| Field | Required | Description |
|-------|----------|-------------|
| `type` | Yes | The meeting type. Should be a key in `meeting_types`; a type that is not is reported, and its preparation mode defaults to `single` |
| `days` | Yes | Days the series meets. An unknown day is dropped and reported -- a typo never empties the schedule |
| `time` | Yes | `HH:MM`, in `timezone` |
| `timezone` | No | IANA name. An unknown zone skips the entry with a problem rather than guessing a zone |
| `duration`, `prepare_lead`, `transcript_wait` | No | `30m`, `4h`, `1h30m` or a bare number of minutes |
| `unattended` | No | `prepare` and/or `process`. **Absent means nothing runs unattended**; an unknown step is dropped and reported |
| `apply_ledgers` | No | `true` lets an unattended run write the ledger changes it proposes. Meant to be set once a series has run cleanly for a while |

**Absent means off.** A series without `meetings:` is never touched by a scheduler and every
reader behaves as before. Resolution reads the folder's **own** config only: walking up, the first
directory holding `.claude/ops-config.yaml` or `_ops.yaml` is where the declaration must be, and if
neither file there has `meetings:` the folder declares nothing. A schedule -- and with it an
unattended permission -- is never inherited from an org or vault layer. The list is taken whole;
`meetings: []` declares none.
`python3 ~/.claude/skills/ops/meeting_schedule.py --dir <folder>` prints what resolves, with the
next meeting's windows and any problem.

Where `schedule_days`/`meets` are not declared for carry-forward, the agenda generator reads the
declared days from here, ahead of the older `meeting_types.<type>.schedule` shape.

---

## Templates

Optional. Custom template paths.

```yaml
templates:
  meeting_reflection: path      # Meeting reflection template
  task_document: path           # Task document template
```

---

## Summary Sections

Optional. Defines custom section structure for meeting summaries. When defined, overrides the default TWO-TIER format from CLAUDE.md with a structured section layout (e.g. for development standups).

```yaml
summary_sections:
  - name: string               # Section name, e.g. "Completed", "In Progress"
    type: enum                 # table, subsections, freeform
    columns: [string]          # Column headers (if type=table)
    trigger: enum              # always, if_mentioned, if_relevant
```

### Section Types

| Type | Usage | Requires |
|------|-------|----------|
| `table` | Tabular data (completed items, action items) | `columns` |
| `subsections` | Named sub-topics with bullet points (technical updates, issues) | -- |
| `freeform` | Free-form text or mixed content (status summary) | -- |

### Example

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
```

---

## Status Terminology

Optional. Domain-specific status terms that extend or override the base terminology for work status and resolution tracking.

```yaml
status_terminology:
  work_status: [string]        # e.g. [VERIFIED, DISPLAYED, NOT_TESTED, ISSUE, PARTIAL]
  resolution_status: [string]  # e.g. [FIXED, IMPROVED, WORKING, BLOCKED, DEFERRED]
```

When defined, these terms are used in summary sections and status tables. When not defined, the standard ops-base terms apply (P0-P3 priorities, BLOCKED/IN PROGRESS/ON TRACK/TODO/COMPLETE).

### Example

```yaml
status_terminology:
  work_status:
    - VERIFIED
    - DISPLAYED
    - NOT_TESTED
    - ISSUE
    - PARTIAL
  resolution_status:
    - FIXED
    - IMPROVED
    - WORKING
    - BLOCKED
    - DEFERRED
```

---

## Issue ID Format

Optional. Defines the format for issue identifiers.

```yaml
issue_id_format: string        # e.g. "[SEVERITY]-[YYMMDD]-[###]"
```

When defined, issues and bugs should be assigned IDs following this pattern. When not defined, no structured issue IDs are used.

### Example

```yaml
issue_id_format: "[SEVERITY]-[YYMMDD]-[###]"
# Severity codes: CRIT (P0), HIGH (P1), MED (P2), LOW (P3)
# Example: CRIT-260212-001
```

---

## Domain Additions

Optional. Skill-specific sections to add to summaries.

```yaml
domain_additions:
  - section: string             # Section name
    trigger: string             # When to include (always, if_mentioned, if_relevant)
    format: string              # Section format description
```

### Example

```yaml
domain_additions:
  - section: Board Relevance
    trigger: if_relevant
    format: Items requiring board attention
  - section: Risk Assessment
    trigger: if_mentioned
    format: Identified risks and mitigations
```

---

## Strings (i18n)

Optional. Configurable UI strings for section headers, annotations, labels, and filename keywords. Allows skills to produce output in any language without hardcoded text.

```yaml
strings:                              # Optional: UI string overrides
  metadata:
    created: string                   # Footer label for creation date
    updated: string                   # Footer label for update date
    generated: string                 # Footer label for generated timestamp
  annotations:
    outcome: string                   # Post-meeting outcome tag, e.g. "[UTFALL]"
  preparation:
    context: string                   # "Kontext" / "Context"
    open_actions: string              # "Öppna åtgärdspunkter" / "Open action items"
    your_actions: string              # "Dina" / "Yours"
    suggested_topics: string          # "Föreslagna samtalsämnen" / "Suggested topics"
    background: string                # "Bakgrund: Relationen i korthet" / "Background"
    new_actions_post: string          # "Nya åtgärdspunkter efter mötet" / "New action items"
    reflections: string               # "Reflektioner" / "Reflections"
    post_meeting_note: string         # "insikter från genomfört möte" / "post-meeting insights"
  transcript:
    next_steps: string                # "Nästa steg" / "Next Steps"
  changelog:
    preparation_label: string         # "Förberedelse" / "Preparation"
    transcript_label: string          # "Samtal" / "Call"
  meeting_types:
    call: string                      # "Samtal" / "Call"
    meeting: string                   # "Möte" / "Meeting"
  filename_keywords:
    # CR-089: English in every language (role keywords are identifiers); legacy values stay readable
    preparation: string               # "agenda"  (legacy: "förberedelse" / "preparation")
    call: string                      # "summary" (legacy: "samtal" / "call")
    summary: string                   # "summary" (legacy: "sammanfattning")
    standup: string                   # "standup"
```

### String Resolution Order

Skills resolve strings in this order (first match wins):

1. **Config `strings`** -- if the loaded config defines a string, use it
2. **Language-matched defaults** from `base.yaml`:
   - `language: swedish` -> `strings_sv` block
   - `language: english` -> `strings` block
   - `language: input` -> match detected transcript/content language
3. **Hardcoded fallback** -- strings already in skill templates

This means configs can override individual strings without providing the full table.

---

## External Systems

Optional (CR-054). Declares the systems a folder's work actually lives in, so a
tool need not guess and a person need not remember.

The motivating case: a recap staged in `_outbox/` has to reach a specific Teams
chat, and nothing said which. The chat was chosen from a live list of seventy by
recognising the name — which works until it does not, and leaves no record of
where the project posts.

```yaml
external_systems:                 # Optional. Everything under it is optional too.
  chats:                          # Chat destinations this folder's work goes to
    - id: string                  # REQUIRED. The platform's own identifier
      name: string                # REQUIRED. What a person calls it
      platform: string            # Default: teams
      purpose: string             # Optional. Why this chat, e.g. "standup recaps"
      default: boolean            # Optional. Offer this one first
      kind: group | direct        # Optional (CR-145). Default: group
      person: string              # Required with kind: direct. The person on the
                                  #   other side, resolved against `people:`
  repos:                          # Source repositories this folder's work concerns
    - url: string                 # REQUIRED. The repository, e.g. github.com/org/name
      name: string                # Optional. Short name; defaults to the last path part
      reads: [string]             # Optional. What may be read: docs, issues, releases,
                                  #   pulls. Metadata only - never the code itself
      purpose: string             # Optional
  jira:                           # Issue boards this folder's work is tracked on
    - key: string                 # REQUIRED. The project key, e.g. ABC. An issue
                                  #   key or a browse URL is accepted and reduced
      name: string                # Optional. What a person calls the board
      reads: [string]             # Optional. What may be read: issues, sprints,
                                  #   releases. ABSENT means the default applies;
                                  #   [] means read nothing -- a different statement
      purpose: string             # Optional
      default: boolean            # Optional. Offer this one first
```

### What this block is, and is not

**It is a declaration, not a credential.** No tokens, no secrets. How a tool
authenticates is its own business and lives in that tool's config; this only says
*which* chat and *which* repository. That separation is why the block can sit in
a vault file at all.

**A tool may not invent an entry.** The block is hand-written, by the person who
decides what a project's channels are. A dispatcher reads it and offers what it
finds; it never appends a chat it happened to send to, because that would turn an
accident into a declaration.

**A `repos:` entry may be PROPOSED from the status reports, and confirmed (CR-151).**
`propose_repos.py` reads the declared `vault_reports:` series over a window and counts
the repositories they name; it prints a proposal and writes nothing. The block is
written only by a second run naming what the operator confirmed, and the entries it
writes carry a comment saying so, with the basis and the date. That is the same rule
as above, not an exception to it: the declaration is still the operator's, and what the
helper contributes is the reading. The reason it exists is that a project declared one
repository while its release depended on at least seven others, and the only place that
said so was the daily status report. New entries default to `reads: [pulls, releases]`;
`issues` is added by hand.

**A missing block is not a defect.** It means nothing has been declared for that
folder, and a tool should fall back to whatever it did before rather than refuse
to work. Most folders will never need one.

### `kind: direct` -- a one-to-one conversation as a declared source (CR-145)

A `chats:` entry may be `kind: direct` with a `person:`. It is read exactly as a group chat
is -- same archive, same id match, same message reader -- and the only thing the kind changes
is what the output CALLS it: `direct: <person>` rather than the conversation's title, in the
sources block, in the *Built from* line and in the digest marker.

**Why:** measured, an operator sent four one-to-one questions after a meeting, to the people
who owed the answers. The archive read only declared group chats, so the replies were
invisible to everything downstream and the operator relayed them by hand. A conversation title
is not the fact a reader needs; *whose reply arrived* is.

`person:` is resolved against the project's `people:` roster -- declared name, alias or first
name, the same resolution the round table and the per-person check use -- and the output then
uses the roster's own spelling. A `person:` no entry answers to is a config finding, **not a
dropped source**: the chat is still read and the declared spelling is kept, because a name the
roster does not hold is still the only thing that says whose reply this is. A `direct` entry
with no `person:` is a finding too; an unknown `kind:` reads as `group` and is reported.

**External dependency:** the archive has to CONTAIN the direct conversation. Declaring
`kind: direct` here does not make an archiver fetch one -- the matching option belongs to the
chat archiver, which is a separate tool in a separate repository. Until it writes the
conversation to `<venture>/.teamschats/`, a declared direct chat reports *declared chat not in
the archive*, which is the honest answer and the same one any unreachable chat gets.

**`reads:` under a repo is a scope, not a capability.** It states what a tool is
welcome to look at. The intended use is metadata — documentation, issues,
releases, pull requests — not cloning a codebase into the vault. The agenda
generator honours `issues`, `pulls` and `releases` (CR-101); a repository that
declares only `docs` produces a skip note, never an empty-looking appendix.

**The archive's recorded `reads` decide what the generator can use (CR-157).** A project cannot widen what an archiver fetches by editing its own `reads:`: the scope is the archiver's own configuration, recorded per repository in the archive's `_repo.json`. When the archive records fewer reads than the project declared, the sources block names both lists (*the archive reads only docs; the project asked for pulls, releases; the archiver's own configuration decides*), flagged `SCOPE` when something is still readable and `NOT READ` when nothing is; `--check` prints the same as a `read scope` note, which never fails the check. Where the archive reads more than was declared, the declaration wins and nothing is said.

### Inheritance

Resolved by the normal chain (`config_resolution_order`): the nearest `_ops.yaml`
walking up wins. So an org-level chat can be declared once in
`<vault>/<org>/_ops.yaml` and a project overrides it with its own.

A project that declares `chats:` replaces the inherited list rather than adding
to it — a project posting to its own standup chat does not also want the org's
general channel offered first. Use `team_additions`-style explicitness if both
are wanted: list both in the project.

### Example

```yaml
external_systems:
  chats:
    - id: "19:meeting_ZjNiY2ZjMGQ...@thread.v2"
      name: "mobile-app R4+R5 standup"
      purpose: "standup recaps and release notes"
      default: true
  repos:
    - url: "github.com/example-org/mobile-app"
      reads: [docs, issues, releases]
      purpose: "release notes and open issues referenced in recaps"
  jira:
    - key: "ABC"
      name: "Mobile app board"
      reads: [issues, releases]
      purpose: "what is planned, as against what shipped"
      default: true
```

### `external_systems.linkedin:` -- a personal network archive, if one exists

**Optional, and almost always absent.** This key defines how a LinkedIn member-data archive is
*declared and read* **if** a vault happens to carry one. Nothing in core-skills fetches it, and no
skill requires it: a vault without the key behaves exactly as before.

It is documented here for the same reason `repos:` and `jira:` are — so that a reader walking a
folder's config knows what the key means when it is present, rather than guessing.

```yaml
external_systems:
  linkedin:
    member: firstname-lastname   # whose archive this is; one member per declaration
    levels: [graph, activity]    # which groups of data the fetcher may write
    archive: .linkedin           # optional; the dot-folder, relative to the owner folder
```

| Field | Rule |
|---|---|
| `member` | Required. The archive has exactly one subject, unlike `repos:` or `chats:` |
| `levels` | Required. What the fetcher is permitted to write. The fetcher owns the actual domain list; this says which *groups* are allowed, never which fields |
| `archive` | Optional, default `.linkedin`. A dot-folder, excluded from routine reading like the other archives (CR-034) |

**Declared under a person's own folder, not a venture's.** A personal network crosses every venture,
so filing it under one would be wrong and duplicating it under each would be worse. That is the one
way this archive's placement differs from `.teamschats/`, `.githubmeta/` and `.jirameta/`.

**The fetch record is CR-088's, unchanged.** `<owner>/.linkedin/_fetch.json` carries `source`,
`last_attempt`, `last_success`, `result`, `detail`, `host` and `tool`, with `result` inside the
declared vocabulary (`ok` | `partial` | `auth_required` | `error` | `timeout`). A fetcher that found
some data not yet prepared by the source writes `partial` and names the rest in its own fields --
never a new `result` value, which a reader would treat as `error`.

#### How a skill may read it

As **standing context, never as authority** -- the same contract `/preparation` already follows when
it reads a `_company/` facet (CR-125):

| | May read | May write |
|---|---|---|
| The fetcher that owns it | -- | only inside its own dot-folder |
| `/preparation`, `/ops`, any authoring skill | yes, citing the fetch date | **never** |

- **Cite the fetch date** whenever a fact from it is used. A job title in a six-month-old snapshot
  is a claim about the past, not about today.
- **Fail soft.** Absent archive, stale archive, `result: partial` -- the skill proceeds without it
  and says nothing, exactly as it does when a folder declares no company profile.
- **Never create or amend a contact from it.** `_contacts/` is authored by hand; this is fetched and
  replaced wholesale, and carries people the user has no relationship with. A machine-maintained
  reading must not be written into a hand-maintained record.
- **Never treat an absence as a fact.** Someone missing from the archive is not someone the user
  does not know.

**No skill in this repository reads it today.** This section defines the shape so that one could,
and so that an archive written by an outside tool lands somewhere a reader already understands.

---

## `view_files:` -- the vault's own names for the files the suite must find (CR-171)

**Optional; the shipped defaults are in `ops-config/base.yaml`.** A vault names its working
surfaces in its own language. Those names are **data, not literals**: `identifier_language` has
said since CR-049 that a word a person reads lives in a settings file, so that changing it is a
settings change and not a code change. Two of them had nonetheless leaked into the suite as
literals -- a triage document in a skip-list in `survey.py`, a generated view asserted in a test
-- which meant a vault working in another language could not rename either without editing this
repository.

```yaml
view_files:
  triage: "<the vault's name for it>.md"      # the human-owned triage working surface (CR-022)
  tasks_view: "<the vault's name for it>.md"  # the generated task view in _inbox/ (CR-035, CR-162)
```

**The shipped values are in `ops-config/base.yaml` and are deliberately not repeated here** --
this page is under `skills/`, so writing them out would be the same leak the key exists to
prevent, and `check-terms.py` rejected exactly that while this section was being written.

Resolution: the suite's `ops-config/base.yaml`, then the vault's `_config/base.yaml`, which wins
per key. A key that resolves to nothing is simply absent, and its file is then treated as ordinary
inbox content -- no name is hardcoded as a fallback anywhere in the suite, because a default
spelled in code is the same literal one indirection further away.

`scripts/check-terms.py` rejects any of these values written as a literal in skill code, skill
prose or a test. The settings file is where they live; nowhere else.

## `vault_conventions:` -- a vault's overrides of the shared contract (CR-170, CR-180, CR-182)

**Optional.** `ecosystem.yaml` carries the contract and its defaults. Where a vault's own
arrangement differs, it says so here rather than by having someone remember -- and **the vault's
declaration wins over the contract default.**

```yaml
vault_conventions:
  audio_archive: "//<host>/<share>/<path>/"   # where routed audio goes (CR-170)
  binary_archive:                             # where heavy binaries go, per venture (CR-182)
    personal: "//<host>/<share>/<personal>/"
    <venture>: "//<host>/<share>/<venture folder>/"
  walk_skip: ["_cards/"]                      # extra folders every walk skips (CR-180, CR-182)
```

| Key | Means |
|---|---|
| `audio_archive` | Where audio goes when its entry is routed. The contract's default is `.archive/.audio/`; a vault whose audio archive lives **outside** the vault declares the real destination here. The contract requires only that a destination exist and that the inbox not be it |
| `binary_archive` | Where heavy binaries (slides, screenshots, decks, PDF bundles, video) go, one host address per venture plus `personal`. **The destination follows whose work the material is**, not whose name it was presented under. Absent, a skill asks. Same pointer rule as `audio_archive`: the host address, never a mount point |
| `walk_skip` | Folder names **added** to the contract's `walk_skip` list -- for a vault that renamed `_callcards/` or `_toread/`, or has a view of its own. Additive only: a vault cannot remove a contract name. Read by `skills/ops-base/walk_skip.py` |

**Why a vault would override it.** The shipped default keeps audio inside the vault, which is
right for a vault that is not synced and wrong for one that is: the raw recording is the source of
both the read-blocked transcript archive and anything derived from it, and on a cloud-synced vault
it sat unprotected while its derivatives were locked. A vault with an archive host of its own
points at it, and then the file leaves the vault entirely.

**The pointer is written in a form that resolves from any machine.** Where the destination is a
network share, declare the host address (`//<host>/<share>/...`), not a machine-local
mount point -- a mount point is true on one machine and meaningless on the next, and the
entry's `audio_path` is read by whichever machine opens the vault.

**Removal still requires verification.** `audio_archive` says where the counterpart goes; it does
not authorise deleting the vault copy. That needs a counterpart verified on `mdat` payload
(`skills/inbox/audio_verify.py`), never on size or bytes.

## Project-Level Overrides

Project configs support additional properties:

```yaml
# Extend org team with project-specific members
team_additions:
  - name: string
    role: string
    areas: [string]

# Override specific config values
language: enum                  # Override org language
swedish_chars: enum             # Override org swedish_chars policy
```

---

## Complete Example

```yaml
schema_version: "1.8"
organization: Acme
language: per_claude_md
swedish_chars: strict

team:
  - name: Bob
    role: CEO
    areas: [strategy, board, finance, marketing]
  - name: Carol
    role: COO
    areas: [operations, india-team, development]
  - name: Alex
    role: CAIO
    areas: [ai-strategy, product, architecture]

responsibility_matrix:
  budget:
    primary: Bob
    secondary: Carol
    support: Alex

terminology:
  - term: Board
    definition: Acme board of directors
  - term: India team
    definition: Development resources in India

workflows:
  update_files:
    - summary
    - changelog
  action_propagation:
    enabled: false

domain_additions:
  - section: Board Relevance
    trigger: if_relevant
    format: Items requiring board attention

strings:                              # Optional: override specific strings
  annotations:
    outcome: "[RESULTAT]"             # Override default [UTFALL]
  metadata:
    created: "Skapad"                 # Override default "Dokument skapat"
```
