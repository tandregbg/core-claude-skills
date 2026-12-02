# Changelog

All notable changes to core-skills will be documented in this file.

<!-- Release process: docs/RELEASING.md (CR-026) is authoritative.
Short form: implement generic -> private CR spec updated same session ->
CHANGELOG/README/ecosystem bump -> alignment check -> commit -> push
(pre-push guard scans added lines) -> webpage+Marvin on version change. -->

## [1.99.11] - 2026-12-02

**Contract 56 (unchanged).** The task view takes only what needs a decision from the folder ledgers (CR-195, correction).

### Changed
- **`survey.py --table` reads folder ledgers in two modes** (CR-195, correction). Read in full, one vault's view grew
  from 376 rows to 2,750 -- every open entry of 86 folder ledgers -- which buries the review surface it was meant to
  complete. The default is now `--folders stale`: a stale ledger's overdue and P0/P1 entries, plus every stale ledger's
  note under its project; the same vault gets 508 rows (376 inbox, 132 from 19 stale ledgers). `--folders all` is the
  full read; `--inbox-only` is unchanged. A stale ledger with nothing urgent still gets its note. 4 new tests.

## [1.99.10] - 2026-12-02

**Contract 56 (unchanged).** The insight-gap check can find gaps again. Skill text only.

### Fixed

- **CR-197 -- the vault-root ledger is not every folder's parent.** `/analytics backlog` step 5 excluded a
  folder when an ancestor up to four levels held an `_insights.yaml` (CR-099). Since `/insights compile`
  writes skill patterns to the vault-root ledger, every folder had that ancestor and the check reported 0
  gaps. The ancestor rule now ignores the vault-root `_insights.yaml` and any ledger whose active entries
  are all `skill_pattern`. The exclusions line names the ancestor-`_insights.yaml` cause and counts the
  folders the ignored ledgers would have excluded separately, so the change shows in the next run. The
  gap logic lives only in `skills/analytics/SKILL.md`; there is no script to change.

## [1.99.9] - 2026-12-02

**Contract 56 (was 55).** A wiki article can say it is private. Additive: a reader that does not know
the key decides as before.

### Added

- **CR-196 -- `private: true` in a wiki article's front matter.** `/insights synthesize` writes it when the
  article's text draws recognisably on private material -- personal finance, family, health,
  board-private deliberations, assessments of named individuals -- whatever the share of private
  sources; otherwise it writes nothing. A reader deciding privacy from the source share (private when at
  least half the sources are) shows a mixed article by default, and only the synthesis step knows what
  the text says. A person may set or remove the key; a refresh carries an existing `private: true` over
  and never removes one it did not write in the same run. The run report lists the articles it marked.
- **`ecosystem.yaml`:** the `.knowledge/wiki/` entry declares its `front_matter` (`sources`, `updated`,
  `related`, optional `private`), a person as writer of the `private` key only, and the dashboard as
  reader; the generated-surface rule says the same. A reader treats `private: true` as private whatever
  its own rule says; absent means its rule decides.

## [1.99.8] - 2026-12-02

**Contract 55 (unchanged).** The task view reads every local ledger, not only the inbox's. `survey.py`'s
input widens; no schema changes.

### Changed

- **CR-195 -- the task view reads every ledger.** `survey.py --table` also reads every local
  `<folder>/_tasks.yaml`: the walk skips the contract's `walk_skip` list and every dot-folder, and leaves
  out a folder whose effective `workflows.task_ledger.mode` is not `local` (nearest declaration wins, up
  to the vault root). Their open entries join the same venture -> project grouping through the same map;
  an entry without a `context` takes its ledger's, and an unmapped one is placed by its folder's top level.
  - **`Källa` cell.** With folder ledgers each row has eight cells, `Källa` naming the folder whose ledger
    holds it (`_inbox` for the inbox's), so a `Godta` decision is written back to the right file.
  - **Stale-ledger note.** A ledger whose `last_updated` lags its folder's newest dated file by more than
    `--stale-days` (30, the `/ops check` class 2 threshold) gets one line under its project heading. A
    ledger without `last_updated` gets no note; the header counts it.
  - **`--inbox-only`** prints the view as it was, byte for byte; a vault whose folder ledgers hold no open
    entry gets that view anyway. The other views still read the inbox ledger only.
  - Ids are sorted through `id_key`, so a text id among integers no longer raises.
  - `skills/inbox/SKILL.md` documents the widened view; `tests/test_cr195_every_ledger.py` adds 15 tests,
    and the CR-173 source assertion on the two row orders is re-derived.

## [1.99.7] - 2026-12-02

**Contract 55 (unchanged).** `/transcript` learns nine problems that recurred across folders and months in
its own execution feedback, each one a check at the step where it was missed. Skill text only.

### Changed

- **CR-194 -- what the transcripts taught `/transcript`.** From the 2026-12-02 `/insights propose` run,
  applied at the steps the proposals name:
  - **Step 0.8 (new): one meeting or several recordings.** Before summarising several recordings, or one
    beside a same-day summary with the same counterpart, decide which case it is -- a broken call, parallel
    captures, parts, or a later recording the same day -- and say so in the header. A parallel capture is
    listed, never dropped; a part is *del 1 av ?* until the last arrives; a later recording corrects what
    the day's earlier documents already say.
  - **Background audio is not a speaker.** A label with no conversational content (television, radio, a
    video in the room) is left out of the summary, the action table and the participants, named once in
    the header, and its content gets no name checks.
  - **Supplier metadata is unconfirmed.** Title, summary, chapters, participants, suggested filename,
    extracted dates and voice-match names are hypotheses; the transcript text wins. Step 2.5 names a file
    from `dt_filename` only when the text supports its description; times go to local time.
  - **Name checks (proposals 3 and 5 merged).** The known-entity set includes the folder's written side
    sources from the recording day and the day after; a name that matches a known person is checked
    against that person's context before it binds (`Name?` with alternatives when it does not fit); a name
    that matches nothing is first searched for by its surrounding facts in those side sources.
  - **Domain terms, not only names.** CR-017 item 5 checks meaning-bearing terms against
    `terminology[]` and precedent, catching ASR errors that land on real words.
  - **Conflicting facts.** A fact that contradicts the folder's precedent is written with both values and
    their provenance; the verification note says which one the summary relies on.
  - **Content test at folder choice.** The vault's content test is applied before a folder is proposed;
    a failing section goes to the contact folder as its own summary.
  - **Prepared items not taken.** With a linked preparation, the summary carries one
    `**Ej tagna ur förberedelsen:**` line; `/ops` Step 9 writes the same line.
  - A new check that can only ask writes `[OPEN: ...]` in an unattended run (CR-179). The nine proposals
    are archived under `docs/proposals/generated/.applied/`; the two 261105 proposals stay open.

## [1.99.6] - 2026-12-02

**Contract 55 (unchanged).** Cleanup after the 2026-12-02 consistency review. No skill behaves
differently; the `ecosystem.yaml` edits correct declarations to what already shipped.

### Changed

- **CR-193 -- argument-hints and a check for them.** `/inbox` offered `process` (now `route`), `/tasks`
  offered `show` and lacked `list`/`cancel`, `/insights` offered `normalize` (now `migrate`), and `/outbox`
  lacked `close --all-resolved` and `close --all`, which the skill documents and `/ops check` class 4
  offers -- both are now declared in `ecosystem.yaml` too. `scripts/check-terms.py` gains an
  argument-hint check: every word a hint offers as a subcommand is declared, and every declared
  subcommand except `help` is offered (skills whose only subcommand is `help` take input and are not
  checked). It fails on a stale hint, and the alignment script reports it.
- **Versions.** `schemas.contact_meta` says 1.2 (it said 1.1 since 1.99.0); `schema_version` in
  `ops-config/schema.md` and `base.yaml` follows `schemas.ops_config` (1.8), and the schema says nothing
  reads it.
- **`/transcript` insights template** at schema 3, with type `metric` and confidence `consensus`.
- **Copied skip lists** in `/analytics`, `/insights`, `/preparation`, `/transcript` and `/ops` name the
  `walk_skip` list instead of repeating it; extras a walk skipped before (`clones/`, `.git/`,
  `node_modules/`, `.ephemeral/`) stay named.
- **`/ops check` classes** written in order 1-12; class 11's sentence is whole again, with the CR-137
  link-scope paragraph under it; the scoreboard example counts 12 classes.
- **Reader/writer lists:** `<folder>/_tasks.yaml` adds `/outbox` as writer and `/preparation`, `/inbox`
  as readers; `<folder>/_meta.yaml` adds `/transcript` and `/preparation` as readers.
- **Removed skill names** in `/transcript` and the `update-skills` example are replaced by current ones.
- **Proposals index:** CR-080 moved to Implemented (v1.88.0); "Highest implemented: CR-070" replaced by
  a pointer to the CHANGELOG; CR-173 was used twice, both keep the number, and the second use
  (v1.96.1) has its own row and a note.
- **Public text:** downstream skill, repository and product names in live skill text, docs and one
  test are replaced by generic descriptions; historical CR files are unchanged.
- **`update-skills` step 3** links a `skills/*/` folder only if it has a `SKILL.md`, as `install` does.
- **Tests:** the CR-180 inline-skip-list test is re-derived (a walk names `walk_skip`, and no copy
  remains); the CR-135 prefix test uses an invented project name.

## [1.99.5] - 2026-12-02

**Contract 55 (unchanged).** An organisation config skill is a fallback, and the text says so.

### Changed

- **CR-192 -- config skills are a fallback, not removed (ops-base, `/ops`, READMEs).** The text called
  `*-ops-config` skills deprecated and "removed v1.17.0", while the same text still loaded them as a
  fallback with a warning, and the 1.17.0 entry is about something else. It now says what is true: the
  vault `_ops.yaml` is the source, and a config skill is a fallback used only where no `_ops.yaml`
  matched, with a one-time warning. `/ops status` checked only three example organisation names, so a
  downstream config skill that had drifted from its vault `_ops.yaml` was never reported; it now lists
  every installed `*-ops-config` skill and whether a vault `_ops.yaml` exists for it, and offers the
  fix without applying it. Loading order and the fallback itself are unchanged.

## [1.99.4] - 2026-12-02

**Contract 55.** A two-way thread has one writer: `/correspondence`.

### Changed

- **CR-191 -- `/inbox` and `/ops process` hand a two-way thread to `/correspondence`.** `/inbox` routed
  a thread to `/ops process`, which filed it under `correspondence.path` or `correspondence/`, while
  `/correspondence` lets the subject decide the folder and appends to the thread's existing file. `/ops`
  never looked for that file, so one thread could become two living files in two folders. Now `/inbox`
  routes threads to `/correspondence`, and `/ops process` hands one there with its project folder (and
  `correspondence.path`, when set) as the folder proposal. One-way material stays with `/ops` as
  `content`. `/correspondence`'s own folder and append rules are unchanged.
- **`ecosystem.yaml`:** the thread file `<folder>/YYMMDD-correspondence-<person>-<topic>.md` is declared
  in `vault_conventions.per_folder` with `/correspondence` as its only writer, and the skill's registry
  description says so. Contract 55.

## [1.99.3] - 2026-12-02

**Contract 54.** One name-resolution order, stated once.

### Changed

- **CR-190 -- the Resolution Algorithm in `contact-meta-schema.md` is the only order.** Three skills
  resolved a bare first name in three orders: the schema had no `people[]`, `/transcript` put
  `people[]` first, and `/ops` had no `aliases_within` -- so the same name could become different
  people depending on the skill (CR-186 had updated only `/transcript` and `/preparation`). The order
  is now file name, `people[]`, `aliases_within` (longest prefix), contacts, `team[]`, folder name,
  written once in the schema. `/ops` (Step 1, Step P2) and `/transcript` follow it by reference instead
  of restating it, and `/ops` thereby gains `aliases_within`. The five `aliases_within` rules and typed
  queries are unchanged; `_meta.yaml` stays at contact-meta v1.2. Contract 54 because a reader at 53 can
  resolve a name declared in both `people[]` and a contact to a different person. A third restated
  order, in `/transcript`'s participant filename step, now references it too. 2 new tests; the 1.99.0
  contract test asserts at least 53, as the earlier contract tests do.

## [1.99.2] - 2026-12-02

**Contract 53 (unchanged).** The agenda is called agenda everywhere and lives with the meeting.

### Changed

- **CR-189 -- `/preparation` and `/transcript` Step 1.5 use `agenda`, and the agenda lives in the
  meeting's folder.** Since v1.79.0 (CR-089) the keyword was `agenda`, but `/preparation` still saved
  as `förberedelse`/`preparation`, looked for previous preparations only under those names, and
  `/transcript` Step 1.5 did the same -- so every agenda written since v1.79.0 was missed. Writers now
  use `agenda`; readers accept `agenda` and also the two older keywords. `/preparation` saves in the
  meeting's folder -- the contact folder, or a series folder outside `_contacts/` whose `_meta.yaml`
  declares `contact:` (CR-185) -- which is the folder `/transcript` already searches. No file is
  renamed. Docs only.

## [1.99.1] - 2026-12-02

**Contract 53 (unchanged).** A task ledger in a contact folder can be written with its scope.

### Changed

- **CR-188 -- `/tasks` knows the `contact` scope (completes CR-152).** CR-152 declared `contact` in
  `task_scopes`, but `/tasks` still listed four scopes and derived the scope from path depth, which can
  never give `contact`. The skill now lists all five in the contract's order, and a ledger under
  `_contacts/<x>/`, or in a folder whose `_meta.yaml` declares `contact:` (CR-185), is `contact`; path
  depth decides the other four as before. Docs only.

## [1.99.0] - 2026-11-28

**Contract 53.** Who a card, a folder and a name are about: a call card follows its material, a folder
outside `_contacts/` names its contact, and an alias can hold only under a path.

### Changed

- **CR-184 -- `_callcards/` loses its fixed count (`ecosystem.yaml`, CR-180's text).** CR-180 capped a
  card at 15 bullets; the renderer that implemented it cut a week of material to three lines, and a
  model choosing a few lines picks the general ones -- the padding the cap was meant to prevent. Now
  every point in situation, do_say and ask ends with the date of the material it rests on and a point
  whose date is not in the material is dropped; the number of points follows the material (a renderer
  may cap a section, never the card); open lists the open tasks connected to the person, not one
  folder's. do_not_say is unchanged: copied from the strategy document, never inferred.

### Added

- **CR-185 -- `contact:` on a folder outside `_contacts/` (contact-meta v1.2).** A one-to-one series
  kept under a venture, as CR-182 routes it, names the contact it is about. A call card is named after
  it, and a reader looking for the person behind a folder asks for `contact`, then `display_name`, then
  the folder name. `/preparation` reads the contact folder as the relationship's context. `/ops check`
  gains `contacts`: a `contact:` naming no folder under `_contacts/` is reported, never guessed.
- **CR-186 -- `aliases_within` on a contact (contact-meta v1.2).** An alias that holds only under a
  path, for a bare first name that means one person inside a venture and others elsewhere. Five rules:
  a fuller name matches as itself first, a scoped alias wins over the name's global meaning inside its
  scope, the longest prefix wins, a same-prefix tie is nobody's (not a global owner's), and a typed query
  is unchanged. A `contact:` must be one plain folder name, matched exactly. `/transcript`
  and `/preparation` apply it for names found in files.
- **`skills/ops-base/contact_names.py`** -- the one reader of both keys (`load`, `resolve_in_file`,
  `resolve_query`, `folder_contact`, `person_of_folder`, `dangling`), so every skill and the check
  apply the same rules. 19 new tests, five of them for edge cases a pre-push review found
  (a same-prefix tie falling through to a global owner, a scalar alias read as letters, a null alias
  read as the word "None", the check reporting valid keys outside a vault, a `contact:` that is a path).

## [1.98.1] - 2026-11-27

**Contract 52 (unchanged).** A preparation asks what the user must have decided, not only what to report.

### Changed

- **CR-183 -- `/preparation` Step 3.5: what does the user need to have thought through?** Before
  writing, the skill looks for a question the other party is likely to open that no file answers
  (direction, budget, whether to continue), an unresolved signal from an earlier meeting, and a
  decision that commits the user beyond this one. If any applies the document **opens** with it,
  before what was delivered: material can be read at the table, a position cannot be formed there.
  Two or three questions with the trade-offs named. It also separates pitching from opening a door and
  names an opening line the user could use. Prompted by six preparations for one contact, none of
  which asked. Written on a second machine as an unpushed commit numbered CR-179, which was already
  taken; renumbered on release. 2 new tests.

## [1.98.0] - 2026-11-27

**Contract 52.** Two reading surfaces for a person, one list of folders every walk skips, and a
rule for where material goes.

### Added

- **CR-180 -- `_callcards/` declared (`ecosystem.yaml`, `ops-base`).** One short card per contact
  folder, read in a minute before the next conversation, and `_index.md` as the cross-section of who is
  next. Written only by a vault-side renderer; blocked for skills. It carries an **underscore** so a
  phone can pin it -- which gives up the structural isolation of `generated_view_isolation`, now a
  named exception, and puts a declared skip list in its place.
- **CR-182 -- `_toread/` declared (`ecosystem.yaml`, `ops-base`, `outbox`).** A reading surface:
  copies of material written for the user to go through, each opening with a line pointing at its
  source, which stays in its home and wins. Read -> the copy moves to `.archive/` and what the user
  wrote in it goes back to the source. Blocked for skills, like `_callcards/`.
- **`walk_skip` -- one list, read, not copied (`ecosystem.yaml`, new `skills/ops-base/walk_skip.py`).**
  An invariant convention naming every folder a walk must not enter: `.archive/`, `.transcripts/`,
  `.handoff/`, `.status/`, `_callcards/`, `_toread/`. A vault may add names
  (`vault_conventions.walk_skip`), never remove one. Seven script walks that filtered only on a leading
  dot -- and so would have walked into both new surfaces -- now read the list: `compile_status.py`,
  `promotion_candidates.py`, `hygiene_check.py`, `themes.py`, `list_projects.py` (both walks) and
  `resolved.py`. The inline skip lists in `insights`, `transcript`, `ops` and `analytics` name both.
- **`binary_archive` (`ecosystem.yaml`, `ops-config/schema.md`).** An optional per-venture map of where
  heavy binaries go, extending CR-170 from audio to slides, decks, screenshots and video. The
  destination follows whose work the material is, not whose name it was presented under.

### Changed

- **CR-182 -- where material goes (`ops-base`, *Where material goes*).** One question per surface: a
  contact folder holds the relationship, not the work; the user's own work lives in the venture's
  project folder with occasions as subfolders, and the contact gets a pointer; prospects live in their
  own folder; decide at creation.
- **CR-182 -- `_outbox/` holds what leaves the vault (`outbox`, *Scope*).** Not storage, not a third
  copy of a publication drafted in an external workspace, and not a reading copy -- that is `_toread/`.

18 new tests (`tests/test_cr180_cr182_walk_skip.py`); each walker test fails when the list is ignored.

## [1.97.1] - 2026-11-20

**Contract 51 (unchanged).** One surface for reviewing tasks, and no save of a broken task file.

### Changed

- **CR-181 -- `/inbox`: one review surface for tasks (`inbox`, `ops-base`, `tasks`).** The survey
  table view is now the **only** place a task review happens: regenerated before every review, the
  grouping taken from the venture map (never rebuilt, never derived from `context`), a subset is a
  filter or a list of ids into the view rather than a new file, and reviewing is never itself an
  entry in the register. Removing entries that stopped being actionable from an external task app is
  the companion sync tool's job. Prompted by two ad-hoc dated audit files in two days, both archived.
- **Validate before write (`ops-base`, *Editing YAML files*; pointer in `tasks`).** A targeted edit to
  a register is parsed as new text before it is saved, and a parse error refuses the save -- extends
  CR-096's re-read-after-writing from catching a broken file to preventing it. The failure it stops: a
  `notes:` item appended after an entry's last key instead of inside its `notes:` list.

## [1.97.0] - 2026-11-17

**Contract 51.** A series can declare when it meets and what may run around it with nobody there;
the run stops at drafts and proposals, and a person applies the rest.

### Added

- **CR-179 -- `meetings:` and `/ops` unattended (`ecosystem.yaml`, `ops`, `ops-config` schema 1.8,
  contract 51, additive).** Recurring series ran the same loop by hand every day they met -- fetch,
  prepare, finish the card, stage, meet, process, recap, stage -- and most of it was already
  deterministic. A companion scheduler can start a step at a fixed time; what it cannot decide is
  what a run may do with nobody there, and that is this suite's to say because it owns what the files
  mean. Two gaps made it impossible: the series wrote their meeting time in three shapes nothing could
  read together, and every step assumed someone answers.

  - **`meetings:`** in the project's config: `type`, `days`, `time`, `timezone`, `duration`,
    `prepare_lead`, `transcript_wait`, `unattended` (`prepare`, `process`; opt-in per step) and
    `apply_ledgers`. **Absent means off.** One reader, `skills/ops/meeting_schedule.py`, resolves it
    from the folder's own config only -- never inherited from an org or vault layer, so a project
    beneath an org that declares its weekly gets neither its schedule nor its unattended permission;
    reports a malformed entry instead of crashing, and never lets a typo in `days` empty the schedule. Its
    `--json` output is the scheduler's arithmetic: start, `prepare_at`, `ready_by`, `transcript_by`.
  - **`/ops orient`** block 1 reads the next session from the declaration -- date, time, type,
    `(declared)`, what may run unattended -- instead of inferring it from the newest note.
    `build_agenda.py` reads the declared days where `schedule_days`/`meets` are not set.
  - **`--unattended` for `prepare` and the process path**, with four differences from the attended
    path: a question is written as `[OPEN: <question>]` where it arises and listed first in the run
    report; outbox status is always `draft`; shared ledgers are proposed, not written, unless
    `apply_ledgers: true`; and only new dated files are created -- an existing file at an output path
    stops the run. `build_agenda.py --unattended` refuses when any file of the agenda set exists (the
    attended guard checks the agenda alone) and puts a `## Fetch problems` block on the card whenever a
    declared source's fetch record is not ok.
  - **The run report** (`skills/ops/run_report.py write`): open questions, fetch problems, files
    written, ledger changes proposed, and any undated file or non-draft outbox status it finds. Kept
    in `<project>/.runs/` as a new dated file and printed as the session's final output, so the
    scheduler can forward it.
  - **`/ops apply <folder> [YYMMDD]`** shows a report's pending ledger changes and writes them on
    confirmation -- four operations only (`insert_before`, `insert_after`, `append`, `create`), all or
    nothing, a YAML ledger re-parsed before anything is written, never into a dot-folder or out of the
    vault, never into a folder that does not exist -- each file staged beside its target and renamed
    into place, and recorded as applied file by file as it lands, so none is applied twice even after
    a failure part-way. Ids are per report: with two reports pending, `--only` takes `<report>#<id>`.
    A damaged report is named and skipped, never a traceback. The interactive session is where
    shared files are edited, so two writers never touch the same ledger at once.

  Unchanged: the attended path in every step; nothing in this suite sends; the read restriction on raw
  transcripts. 58 new tests.

## [1.96.1] - 2026-11-05

### Fixed

- **CR-173: the living task view grouped by context and called it a project.** `match_project`
  prefix-matched in both directions, which is right for `kickoff` -> `Kickoff 2026` and wrong when the
  context IS the venture's name: `acme` matched `Acme Omstart`. **Measured on the operator's
  vault: 104 of 125 Acme entries carried a project label that was false for nearly all of them**,
  and falsely in a heading suffix, which reads as decoration rather than as a claim. A context equal
  to a venture name now matches no project.

### Changed

- **CR-173: `--table --markdown` groups venture -> project -> entries** (was venture -> context).
  Headings read `### <Venture> · **<Project>** — N poster`, a group with no project is headed
  `utan projekt` and sorts last whatever its size, and the row is **seven cells**
  (`# | Kontext | Läge | Uppgift | Förslag | | Godta`) — venture and project moved into the heading
  and the context took their place. This reverses the 261020 note that a row be readable without its
  heading; taken knowingly, at the operator's request, because that note was written when the
  heading led with a slug.

## [1.96.0] - 2026-11-05

**Contract 50.** The first change this suite proposed to itself, from its own compiled patterns,
and shipped the same day.

### Added

- **CR-178 -- `feedback_steps`: the step an `edge_case` names is an identifier
  (`ecosystem.yaml`, `transcript`, `ops`, contract 50, additive).** `source.step` had **120
  distinct spellings** across 362 feedback entries -- `1`, `Step 1`, `Step 1 -- speaker
  attribution`, `Step 1 (proper-noun verification)`, `step 1 / CR-016` -- of which **273 name the
  same step**, Step 1 of `/transcript`, where parsing and speaker attribution happen. The skill
  asked for *"step number where it occurred"*: a description, in a field that is an identifier.

  **The cost is not untidiness.** `/insights compile` Pass 1 is specified to cluster execution
  feedback by `skill` + `step`. With 120 values it cannot, so the 261105 run clustered on tag
  families instead and the grouping the field exists for was never performed -- silently, because
  the pass still produced output. A field that defeats its only reader is worse than an absent one,
  because it looks like it works.

  **Third instance of one defect**, which is the argument for fixing rather than tolerating it:
  CR-049 stated that an identifier is not free text, CR-152 fixed it in the task ledger's
  `source.type` two days earlier, and this is the field next door written by the same two skills.
  The steps are declared per skill as **strings** (`"5.4"` and `"5.5"` as floats would collide),
  each with a label, and a test asserts every declared id has a real `## Step N:` heading so the
  list cannot drift from what it names. Nothing is rewritten: the id is recoverable from the first
  token in **313 of 362** entries, so CR-127's precedent holds and no alias map is needed.
  11 new tests.

### How it got here

- **`/insights propose` ran for the first time** and produced three proposals from the patterns
  `/insights compile` had compiled the day before. This is one of them, taken from proposal to CR
  to release in a day. The other two touch how `/transcript` reports speaker attribution and proper
  nouns and are left for a person to read -- they change judgement, not a data shape.

## [1.95.0] - 2026-11-05

**Contract 49.** The ledger's source vocabulary becomes the contract's, and the shape of a thing is
separated from the channel it arrived through.

### Added

- **CR-152 -- `task_source_types`, `task_scopes`, the alias maps and `source.channel`
  (`ecosystem.yaml`, `tasks`, `ops`, contract 49, additive).** Both enums lived as tuples inside
  `hygiene_check.py` -- the same place the status enum lived before CR-048 moved it into the
  contract, with a rationale that reads as a prediction of this release: *declared here because it
  was not, and three other dialects grew in its absence.* Three grew in the status field. **Twenty
  grew in the neighbouring one**, because `type` asks for the shape and a person filing a task knows
  the channel first: across the vault `email` appears in fourteen ledgers, and on the venture that
  produced the CR `email` plus `mail` held 105 rows against **6** for `correspondence`, the declared
  word for the same material. A declared word losing 105 to 6 is not a discipline problem.

  `source.channel` is new, optional and **open on purpose** -- a declared starter set, no checker of
  its own. Closing it would reproduce in the new field exactly what produced the dialects in the old
  one. Legacy spellings are declared in `task_source_aliases` and are **read, never written and
  never rewritten** (CR-127's precedent one field over): an aliased word is reported as one advisory
  line per ledger naming what it resolves to, not as a finding per row.

  **Both of the CR's open questions were settled by reading the rows rather than deciding in the
  abstract.** `analysis` is a shape the vocabulary genuinely lacked -- 22 rows over four ledgers,
  all of them work the owner raised from their own reading of their own material, which `manual`
  does not carry and `content` is not -- and is now declared. **`async` is not a shape** and is
  deliberately in neither list: row by row it is a pre-meeting update, a self-raised infrastructure
  task and three spreadsheet items, defined by what it is *not*, and mapping it to the nearest word
  is how the nearest word loses its meaning. It stays a finding, which is a question for a person.
  `scope` gains `contact` (six ledgers, a shape with no correct value to write since the vault
  began), and `domain` and `management` alias to `org` through a new `task_scope_aliases`.

  Measured on the vault that produced it: **85 task findings became 60** -- 27 per-ledger legacy
  advisories, 3 advisory scope lines, and **2 genuine findings**, both `async`. 18 new tests.

### Changed

- **Two CR-122 tests re-derived, not loosened.** One asserted the old per-row wording for `email`;
  it now asserts the advisory and still asserts what it was written to protect -- one line for eight
  rows. The other counted four findings on a fixture whose fourth was `analysis`, now a declared
  word, so it asserts three and that `analysis` produces nothing. A test that encodes a contract has
  to move when the contract does, and renaming the assertion would have hidden the change (CR-138).

## [1.94.4] - 2026-11-04

### Added

- **CR-175 -- the compile backlog is one number, computed once (`insights`, `ops`, `analytics`,
  contract unchanged).** CR-020 wrote `last_compiled` so that a never-running synthesis loop would be
  visible instead of silent, and `check` class 2 has read it correctly ever since -- **per folder**.
  On a 133-ledger vault that means the operator meets the fact once per folder, scattered through a
  report carrying eleven other classes, and nothing anywhere states the total. Measured the day
  before this release: **24 ledgers never compiled, 18 stale, 3,389 entries** -- a third of the
  corpus outside the loop, found by a session rather than by the check that was already watching it.

  `skills/insights/compile_status.py` is the arithmetic, and `check` class 2, `/insights status` and
  `/analytics` all call it rather than each implementing the count -- three implementations of one
  number is three numbers, which is why CR-100 put promotion's gates in one script. **Never and stale
  are separate counts**, not one finding with an `or` in it: no stamp means the loop has never run in
  that folder (a setup gap), stale means it ran and stopped (a cadence gap), and the fixes differ.

  Two things the first run against a real vault added to the proposal. **An unreadable ledger is a
  third state**: two files are outside the loop entirely -- one parses as a list, one not at all
  (CR-177) -- and they are neither never-compiled nor stale, so counting them as either would have
  hidden the worst case behind the smaller ones. And **`/analytics` records the ratio as a trend**,
  because a check answers whether the loop is behind today while the snapshot series answers whether
  capture is outpacing synthesis -- the second is what decides between a cadence change and a single
  run. Nothing compiles, promotes or writes. 15 new tests.

## [1.94.3] - 2026-11-04

Found by running the first full compile over a 133-ledger corpus: the scan could not start.

### Fixed

- **CR-177 -- one malformed `_insights.yaml` no longer takes the whole candidate scan down
  (`insights`, contract unchanged).** `promotion_candidates.py` is the single arithmetic for
  promotion by CR-100's design -- compile reads it and a review surface reads it -- which makes it a
  chokepoint. One file in one folder of one venture parses as a **list** rather than a mapping (a
  hand-written corpus in a foreign schema: `topic:` and `insight:`, ISO dates, no `insights:` key),
  and `doc.get` then raised `AttributeError` outside the existing `except`, stopping the scan for
  all 133 folders. A file that does not parse at all was already caught and named; a file that
  parses into the wrong shape has the same outcome and now gets the same treatment -- an entry in
  `unreadable` with a reason naming the type found. CR-145's rule, applied where it was missing: a
  source that cannot be read is named in the output, and a crash is not a report. The run then
  completed: 130 folders scanned, 76 candidate groups, 2 files reported. Neither file is repaired
  here -- they are vault data, and `/insights migrate` is the tool. Whether `compile`, `status` and
  `synthesize` have the same hole in their own corpus walks is not asserted from one fix. 6 new
  tests.

## [1.94.2] - 2026-11-03

The privacy watcher had been reading the wrong tree since it was written, and calling an empty read
clean. Found by running `/ops check` on a vault for the first time in nine days. **Nothing leaked** --
the blocking gate never had the defect.

### Fixed

- **`privacy-scan.sh --tree` scans the repository it belongs to, from any working directory (CR-172).**
  The file list came from `git -C "$REPO" ls-files`, which prints repo-relative paths, and `xargs -0 cat`
  ran in the **caller's** directory. The declared command in a vault config is run by `/ops check` from the
  vault root, so the watcher read the vault: six findings measured, every one the vault's own private
  `CLAUDE.md`, while the same command from the repository answered clean. A path existing only in the
  repository made `cat` fail and `2>/dev/null` hid it, so most of the tree was skipped in silence -- and
  from a directory shadowing nothing at all, `INPUT` was empty and the script printed **`[OK]
  privacy-scan: nothing to scan` and exited 0, a clean verdict on zero bytes read.** `cat` now runs in the
  repository, and a tracked file that cannot be read is reported as **UNSCANNED** and fails the run,
  because keeping `2>/dev/null` would have left the silent half free to return under any other cause.
  **The exposure was bounded and that is verified, not assumed:** the pre-push gate pipes added lines
  through `--stdin`, which resolves no paths, is armed through `core.hooksPath`, and its denylist
  resolves with 82 patterns; a correct full-tree scan is clean. What was lost for four months is the
  second layer -- the sweep that sees the tree rather than one push's added lines.

### Added

- **`tests/test_cr172_privacy_scan_tree.py` -- 5 tests, and the one that cannot fail is deliberate.**
  Each builds a throwaway git repository with the script inside it, so `REPO` resolves to the fixture
  and the real repository is never touched: the verdict is directory-independent, a same-named file in
  the caller's tree is not read, a repo-only file **is** read, an unreadable tracked file is named
  rather than swallowed, and `--stdin` resolves no paths. **4 of the 5 fail against the pre-fix
  script**; the fifth passes against both because the gate never had the bug, which is the fact that
  bounded the exposure. A defect invisible for four months is a missing test, not a missing line.

## [1.94.1] - 2026-11-03

A vault adopted CR-170 within the hour and found the half of it that was missing: the contract said
a vault declares its audio destination and never said **where**. Documentation only, contract
unchanged.

### Changed

- **`audio_archive` says where a vault overrides it, and `view_files` is documented at all
  (`ecosystem.yaml`, `ops-config/schema.md`).** CR-170 shipped the default on the `_inbox/.audio/`
  entry in `ecosystem.yaml` -- which is a file a vault does not edit. The first vault to adopt it
  declared `vault_conventions.audio_archive` in its own `_config/base.yaml`, pointing at an archive
  host outside the vault, which is exactly right and was nowhere written down. The convention now
  states the resolution: the contract carries the default, the vault's config chain overrides it,
  and the vault wins. `ops-config/schema.md` gains a section for `vault_conventions:` as a config
  key and one for `view_files:` (CR-171), which shipped in `base.yaml` with no schema entry -- a
  vault wanting to rename a view had nowhere to read how.

- **The pointer form is part of the rule.** Where the destination is a network share, a vault
  declares the host address (`//<host>/<share>/...`) and not a machine-local mount
  point: `audio_path` is read by whichever machine opens the vault, and a mount
  point is true on exactly one of them. Learned from the adopting vault, which had already written
  it that way.

- **Why a vault would override the default, recorded with it.** Keeping audio inside the vault is
  right for a vault that is not synced and wrong for one that is -- the raw recording is the source
  of both the read-blocked transcript archive and everything derived from it, and on the measured
  vault it sat unprotected in a cloud-synced folder while its derivatives were locked. The default
  is a default, not a recommendation.

## [1.94.0] - 2026-11-03

Three rules the contract half-stated, measured on a live vault and completed (CR-169, CR-170,
CR-171). **Contract 48**, additive: a vault that declares none of the new keys behaves exactly as
before. One bump for three changes, because the same readers read all three and one contract step is
easier to adopt than three.

### Added

- **CR-170 -- audio has an exit, and a verification that makes removal defensible (`inbox`, `ops`,
  contract 48).** `audio_transcript_pairing` is an invariant and was half a rule: it said where audio
  **is** and nothing about where it **goes**, so the folder only ever grew. Measured: **64 files,
  1.6 GB in 14 days, ~115 MB a day**, 15 of them already orphaned by a transcript that had been
  archived without them. The cause is a broken chain, not a vault quirk -- a watcher was retired and
  the recorder that replaced it satisfied the pairing rule on day one while nothing took over the
  exit. **Any suite that swaps a capture tool has this failure available to it.**

  The rule now has a disposition half: routed audio leaves the inbox for a declared `audio_archive`
  (default `.archive/.audio/`), and the entry keeps `audio_path`, `audio_path_was` and
  `audio_archived` so a file in an archive can still be resolved back to its conversation -- on one
  measured archive 69 of 495 files carried a recorder's default name and only the vault register
  could say what they were.

  **The verification shipped as code**, `skills/inbox/audio_verify.py`, because a method that decides
  whether a file may be deleted and lives only in a paragraph is one every caller re-implements. It
  walks the ISO-BMFF boxes, concatenates every `mdat` payload and hashes that. The reason is
  measured: of 64 pairs, 37 existed in the archive and **none was byte-identical** -- 160 to 200
  bytes of container timestamps and sequence numbers -- while **64 of 64 matched on `mdat`**. A byte
  compare calls every one a different recording; a threshold on how much differs is worse, because
  the differing tail is proportional to the file, so the rule is most permissive exactly where the
  stakes are highest. A file with no `mdat` is hashed whole and **says so** -- a comparison whose two
  sides used different bases never reports verified. The tool reports and never removes: **27 of the
  64 existed only in the vault**, 8 of them meeting recordings from a machine that was never in the
  chain, and a sweep written without this rule would have deleted them. 21 new tests, including the
  measured situation rebuilt on disk.

- **CR-169 -- the two drop zones, and what ages them (`ops`, contract 48).** The contract declared one
  drop zone and the vaults used two. `.archive/` against `.ephemeral/` is stale against junk;
  `<inbox>/.files/` against `.ephemeral/` is **destined against undestined, decided at the drop** --
  and that second distinction lived only in one vault's own `CLAUDE.md`. It is the rule that makes
  the 14-day sweep safe: anything allowed to die was declared homeless on arrival, and a sweep over
  material routed by gravity is a guess.

  Both zones had failed, in opposite directions, which is what an uncounted rule does: **`.files/`
  had no ageing rule at all**, so nothing in it could ever be late (8 entries, 52 MB, all past use,
  the oldest five weeks, including a build artifact owned by another repository that belonged in
  `.ephemeral/` and was instead immortal); `.ephemeral/` had **33 of 44** entries past the sweep.
  `stale_vs_junk` now names three destinations and the question that routes to each, both ageing
  zones declare `stale_after_days` (14) on their own entry, and `/ops check` reports each with its
  own meaning -- *a promise nobody kept* against *a sweep that has not run*. Report only; the defect
  measured was an unreported backlog, not an unexecuted deletion. 14 new tests.

- **CR-171 -- a vault's file names are data to the suite, and a check keeps them out of it
  (`ecosystem.yaml`, `inbox`, `ops-config`, `scripts/check-terms.py`, contract 48).** Two halves. The
  grandfather clause in `system_file_language` recorded its **reason as an enumerated list** of five
  Swedish register names, when the reason is a test: *is the name read by a script, and does renaming
  cost more than the consistency gains?* A list goes stale where the test would not -- one vault had
  four more files meeting the same test and named in no list, so a reader comparing vault against
  contract found four violations that were not violations. The clause is now the test, with the list
  kept as examples, and the vault declares its own in `view_files`.

  The sharper half: **two vault-local display filenames had leaked into the suite as literals** -- a
  triage document in a skip-list in `survey.py`, a generated view asserted as contract text in a test
  -- which is exactly what `identifier_language` has forbidden since CR-049, and both arrived *after*
  that rule shipped. A vault working in English could not rename either without editing this
  repository. The names now live in `view_files` in the config chain, `survey.py` reads them, and
  `check-terms.py` rejects any of them written as a literal in skill code, skill prose or a test.
  **The first implementation failed its own check**: it kept the names as a `DEFAULT_VIEW_FILES` dict
  in the script, which is the same literal one indirection further away. They exist in exactly one
  place in this repository now. 14 new tests, one of which plants the leak and requires the check to
  catch it -- a check that cannot be made to fail is not evidence of a clean tree.

### Changed

- **The contract's own prose carried a retired command.** The `.ephemeral/` entry read *"/ops sweep
  flags content >14 days"*; `sweep` became `check` in 1.79.0 (CR-089), three releases before this
  one. `check-terms.py` watches the skills and the README for retired names and has never read
  `ecosystem.yaml`, so the contract was the one surface where a rename could rot unseen. Corrected,
  with a test that walks `vault_conventions` for every retired command name.

- **Three waiting proposals stopped naming a contract number.** CR-126, CR-152 and CR-160 each said
  which number they would take; 48 went to this release, so all three were wrong again within a
  fortnight. They now say *the next free number at implementation* and name today's value as a hint.
  This is the same correction 1.93.0 made for two of them, applied to the third and re-pointed --
  which is the argument for the wording rather than for the number.

**1085 tests, 49 new, no failures.**

## [1.93.1] - 2026-11-03

CR-138's detector is back on, and it found six things (`inbox`, contract unchanged). This is a
correction of released documentation, not a new feature.

### Changed

- **CR-138's contract tests are re-derived against CR-162's output, and the section is corrected in
  six places (`skills/inbox/SKILL.md`, `tests/test_cr138_survey_contract.py`).** CR-162 replaced
  `render_table()` with `render_living()` and rewrote the `/inbox survey` section around the new
  shape, but the tests that bind the section to the generator still called the removed function, so
  all nine classes errored in `setUpClass` and the only detector of this format's drift was off.
  Renaming the call was not the fix: fourteen of the thirty-two assertions described the superseded
  output. Re-deriving them against the real output found **six claims the rewritten section still
  carried from the old one** -- five of them stated with confidence a reader could not check:

  - **`Läge` was documented as a dash for every non-overdue state.** It is the state word, with an
    age only where there is one: `förfallen 20 d`, then the bare `odaterad`, `ingen ålder`,
    `prio utan datum`. The dash was the old `Ålder` column's behaviour.
  - **The header's summary table was documented as per state.** It is per venture
    (`Verksamhet | Poster | Varav att läsa`), which is the grouping CR-162 introduced.
  - **No ordering was stated at all.** Ventures come named-first and working-states-last, contexts
    largest first within a venture, rows oldest first within a context.
  - **The truncation width was unstated** after CR-162 dropped the old numbers: it is 70 characters,
    cut at a word boundary with an ellipsis.
  - **The `### Utanför tabellen` list is documented as part of this view and is not emitted by it.**
    The register-level findings (an undeclared status word, a registered file still waiting) are still
    counted and listed in the situation view (`--markdown`), but **they lost their `Godta` cell**: they
    are reported and nowhere decided. The row now says so rather than being deleted, because a surface
    that quietly stops being offered is how this format drifted the first time.
  - **`--migration` was documented as carrying no `Godta` column.** It carries one. The column is
    therefore not what separates the worksheet from the audit -- the unit is: the worksheet decides a
    context value, the audit decides an entry.

  The file now covers the CR-162 shape (eight cells, the state travelling in `Läge`, a forward-dated
  entry decidable like any other, venture and project dashed where the context maps to neither) and
  CR-163's standing chore. 49 tests, up from 32, and the suite is green again: **1036 tests, 0
  failures** against 987 with 9 errors.

## [1.93.0] - 2026-11-03

Four things the suite already did, named (CR-165 to CR-167) -- and one it does not, found at its own
merge gate (CR-168, sent back). **`contract_version` 47 is published for the first time by this
release**: it was committed to `main` on 2026-10-25 and had no CHANGELOG entry, which is also why
this is a minor and not a patch. Two implementations already on `main` ship with it, named below.

### Added

- **CR-165 -- the checkpoint has a name (`ecosystem.yaml` `terms`, contract unchanged; a `terms` row is
  a vocabulary addition, not a shape change).** The suite's load-bearing idea -- the place where a person
  decides, because generating the obvious answer would be confidently wrong in a way the reader could not
  check -- was declared three times as `manual: true` with a reason and named nowhere, so the landing page
  could render only a count (`3 you`, a number with no noun) and `check-terms.py` had nothing to be
  consistent with. One entry: `checkpoint` / `kontrollpunkt`, with the note that it IS the work rather than
  a stage after it. **The merge check changed the entry.** Of the three phrases the CR proposed to ban,
  `approval step` and `human in the loop` occur nowhere and are banned; **`sign-off` occurs five times in
  skill prose in its ordinary meaning** (an email without one, `[STATUS]` meaning an update or sign-off is
  needed, an external counterpart's sign-off chain, and twice in `/company`'s contract), none of them the
  checkpoint. The rule above the `terms` list says a word with a legitimate second meaning is explained in
  `note` instead of being banned, so it is -- banning it would have failed the check it was added to serve.
  The count the CR asked for: nine ad-hoc statements of the principle across eight files, which is the
  hygiene case and not the consolidation case. No skill prose was rewritten. 9 new tests.

- **CR-166 -- an orientation entry for what the vault ends up knowing, and the check that keeps the block
  honest (`ecosystem.yaml` `orientation`, `scripts/render-loop.py`, contract unchanged).** The question a
  person asks before any of the others -- *what will this know about me once it has been running a while?*
  -- had no answer in the orientation set, although all four parts of the answer have shipped for releases:
  the company profile, the skills and the folder's config, the insights corpus split into confirmed and
  hypothesis, and the declaration of what reads what. The entry is placed first and ends on the sentence the
  CR called load-bearing: none of it is a model of you, it is files you can open, correct and delete.
  **The second half is the real change.** `orientation` carried CR-077's promise *rendered, never restated*
  and nothing enforced it: no script referenced the block, so it could drift from the declaration silently.
  `render-loop.py` now renders and checks **both** README blocks (one script, because two scripts doing the
  same job is the same defect one layer up) and additionally **resolves every entry's `sources`** against
  the contract, so an answer may not cite a declaration that does not exist. `check-components.py` already
  ran it, so the alignment check covers orientation from today. Evidence that the generated block and the
  hand-maintained one were the same text: the renderer reproduces the eight existing rows byte for byte, and
  the whole README diff is the one added row. 13 new tests.

- **CR-167 -- the company profile says what it is not (`skills/company`, no contract, no schema).**
  `/company` stated its structure and never its one durable property, so it read as the weaker thing it
  resembles: a profile written once from memory. One paragraph in `SKILL.md` after *Open and optional* and
  one sentence in the opening of `references/contract.md` (section 7 untouched, reserved for CR-126 and
  CR-130): source-backed, not self-described -- every statement traceable, `check` reporting when the
  sources have moved on, a fact nobody has written as a gap. **One clause was added at the merge:** where
  the only source is a person, that is recorded too, as a dated `interview:<date>` source rather than an
  unmarked fact. Without it the paragraph would have claimed the skill refuses an input it accepts by
  design. No external product, method or person is named. 9 new tests.

### Changed

- **The README no longer counts the entries in this file.** The line read *123 entries* and was written
  when there were 157; it had never been updated and said 123 against 166 today. The sentence next to it
  argues that a second copy of a changelog is a second thing to keep true, and a count of it is the same
  thing one size smaller, so the number is gone rather than corrected.

- **The contract number is settled where three proposals disagreed about it (`docs/proposals/`).**
  `contract_version` moved to 47 on 2026-10-25 and four statements still named the old one. CR-126 ("45 to
  46 if built next") and CR-152 ("46 to 47") now say *the next free number at implementation* and name 48 as
  the value today, because a number written as a constant in a waiting proposal is drift with a date on it;
  CR-160 needed no change -- its own numbering note already explains why its bump is 47 to 48. The board's
  2026-11-03 addendum asked the next release touching the contract to settle this.

### Not changed, and why

- **CR-168 was rewritten instead of merged.** It claimed the layers are built from the record of work that
  happened and never from a description of how the work is done, and made its own merge conditional on that
  claim being read back against the code rather than the documentation. It was, and **two input paths build
  a durable layer from what a person said**: `/company intake` writes an owner's interview answers into a
  facet file, and `/insights scan-claude-md` maps a folder's `CLAUDE.md` -- a written description of how the
  work is done -- into insights that the CR-013 lifecycle can promote to a rule loaded as a standing
  instruction. Neither is a defect and neither should be removed: a company's voice and a folder's
  conventions exist nowhere but in what a person says about them. The claim the suite does keep is narrower
  and is now the CR's: every layer rests on a **recorded** source, dated and attributable, never on recall
  at the moment of writing -- the interview answer becomes a source `check` can call stale, and the
  `CLAUDE.md` entries are deleted and re-extracted when the file moves. The README sentence belongs to the
  next round; rewriting it in the session that found the fault would skip the reading the gate exists to
  force.

### Shipping with this release, implemented earlier

- **Contract 47 (2026-10-25) -- `external_systems.linkedin`, defined.** Purely definitional: nothing in this
  repository fetches or reads it, and a vault without the key behaves exactly as before. Declared so a reader
  walking a config knows what the key means when present. No CHANGELOG entry existed until now.
- **CR-162 (2026-10-26) -- the task audit is grouped by venture and the state travels with the row**, and
  **CR-163 (2026-10-27) -- a standing chore declares itself with `recurring: true`** (`skills/inbox`
  `survey.py`, `skills/tasks` schema). Both were committed to `main` before this release. **Known gap:**
  CR-162 replaced `render_table()` with `render_living()` and rewrote the `/inbox survey` section around the
  new shape, but CR-138's nine contract tests still call the removed function and describe the superseded
  output, so they error. They are not fixed here -- re-deriving a shape contract belongs with the change that
  moved the shape, not with an unrelated release -- and the gap is on the ops board.

## [1.92.9] - 2026-10-22

### Added

- **CR-154 -- a daily-meeting playbook template (`ops`, contract unchanged).** `skills/ops/templates/daily-playbook.md`: the
  generic part of a team's page about its daily meeting, in one page of checklists -- the four parts of the
  meeting, attendance (required; a silent absence is not accepted), the four lines of a person's minute, what to
  do before and after, the roles, where things go. The project's own parts are `{{placeholders}}` that stay
  visible until filled. A new optional `playbook: {path, decisions, stale_after}` makes `check` say, in one line,
  when more than `stale_after` (default 8) decisions in the register are dated after the page's `Reviewed:` date
  (or its file date). Not built: an offer of the template at series set-up, and auto-filling the placeholders from
  the roster and labels (see the CR). 12 new tests.

## [1.92.8] - 2026-10-22

### Changed

- **CR-157 -- when the archiver reads less than the project declared, the source line says so (`ops`, contract
  unchanged).** A project declared a repository with `reads: [pulls, releases]`; its archive recorded
  `reads: [docs]`, because the archiver's scope is its own configuration, not the project's. The generator
  printed *neither issues nor pulls in declared reads -- skipped*, which was wrong about whose reads it meant,
  and the sources block cut every line at 44 characters. It now compares the project's declaration with the
  archive's recorded reads: *the archive reads only docs; the project asked for pulls, releases; the
  archiver's own configuration decides*, in full on its own line, flagged `SCOPE` when something is still
  readable and `NOT READ` when nothing is. `--check` prints the same as a `read scope` note (state `note`)
  that never fails the check. Where the archive reads more than declared, the declaration wins and nothing
  is said. 11 new tests; one CR-101 test changed to the new wording.

## [1.92.7] - 2026-10-22

### Changed

- **CR-156 -- the presence check matches names, not whole row labels, and reads declared leave (`ops`, contract
  unchanged).** The config finding *on the roster, not in the last three rounds* compared the whole row
  label, exactly, so a person in the room every day was reported absent because the note labelled their row
  `Robert (Bob)`. A roster name or alias now counts as present when it is a **whole word** in a row label
  (`Mohamed` is not `Mo`), in any of the three rounds. A new optional `away:` list on a roster entry (the
  shapes `skip_dates` takes, plus `2026-10-26..2026-10-30 leave` strings) stops a person being reported for
  a round day they are away. The message names its basis: *no row matching <name, aliases>*. 16 new tests.

## [1.92.6] - 2026-10-22

The compact agenda keeps what the room confirms (CR-155). CR-148's compact layout, released the day
before, had taken the milestones and then the blockers out of the shared agenda; in use the room had no
dates to look at and no list to confirm, and a person was shown items that were not theirs. This is a
correction of released behaviour, not a new feature.

### Changed

- **CR-155 -- the compact agenda keeps the milestones and the blockers; its round is built from
  assignments (`ops`, contract unchanged).** `layout: compact` agenda is now *Milestones*, *Release
  blockers*, the confirm block and the one-minute round: no *Dependencies* and no *Decisions* section.
  The Demo section sits under the milestone there too, and the lead is the card's (`card.release_blockers:
  false` still gives the no-release lead). **The round's cells come from the tracker's assignments:** each
  person's open `blocker` and `critical` issues (`*open:*`) and fixed ones waiting for their test
  (`*verify:*`); a carried line goes only to its first-named owner, and a line about an issue the tracker
  already lists is not repeated. A tracker login maps to a roster person through a new optional `github:`
  key, else by a name or alias prefix (three letters or more; a tie is unknown). `build_movement` now returns
  every gap-label issue (`gap`), not only the top priority. **New optional key
  `compact.facilitator_dependencies`** (default false): the facilitator's dependencies table is off unless
  asked. Tests: the CR-148 tests that asserted the old agenda are changed (not deleted); 14 new tests.
  Proposal 5 (marking a date copied from a status report) is not built; see the CR.

## [1.92.5] - 2026-10-22

Wave 4: the quality of the text and the sources, and the last of the four waves.
All three CRs were verified adversarially, fixed and re-checked. The verification
found a helper that handed back a config the operator could no longer load, a lint
that reported a wall of findings about text the generator had written itself, and
a narrowing that let an artefact title hide a genuine wrong pronoun.

### Added

- **CR-143 -- generated and staged text uses the roster's names and pronouns, and a lint checks it.**
  A roster entry may declare `pronouns:` (`he`, `she`, `they`) and a `canonical_short:` form, and one
  reader serves both `/ops check`'s new `pronouns` finding and the `/outbox` staging gate, so a draft
  cannot pass the gate and then become a finding. A line naming exactly one declared person and then
  using a singular gendered pronoun of the other form is reported with the declared form; a short
  spelling of a person who declares a canonical one is reported with it. **An unlisted or undeclared
  person is always `they`, never inferred from a name.** The measured incident: an assistant wrote
  the short form and the wrong pronoun in two separate drafts across two sessions, after the roster
  and its own notes had both said otherwise, and the person had corrected it in a meeting weeks
  earlier -- two incidents in about ten days, both caught by the operator and neither by a check.
  `they`, a plural subject of two declared people and a possessive like *their release* are never
  findings: a lint that fires on ordinary prose is switched off, and then it checks nothing. The
  check reads position, not reference, and says so in the finding and in SKILL.md -- anaphora
  resolution is out of reach for a line-based lint, and claiming otherwise would be worse than
  admitting the limit.

- **CR-145 -- a failed or missing source is named in the output, and direct messages can be
  declared.** A `chats:` entry may carry `kind: direct` with a person, read for replies since a send
  and shown in the *Built from* line like any chat; the measured need was an operator sending four
  one-to-one questions after a meeting to the people who owed the answers, whose replies the archive
  could not see, so the operator relayed them by hand. A recording source states its preference
  (`prefer: named-speakers`) and a second recording of the same meeting is listed rather than
  silently dropped -- two recordings existed and nothing in the config said which was the source. A
  recording store declared with `transcripts: store:` earns the *checked* pre-flight row. **The
  `kind: direct` reading depends on a matching option in the chat archiver, which is a separate
  repository: until that ships, a declared direct chat is read but has nothing to read.** The failed
  fetch in the agenda header was already delivered by CR-140 in 1.92.2 and is not duplicated here.

- **CR-151 -- the repository list is derived from the status author's reports, and proposed for
  confirmation.** A helper reads the declared status reports over a window (default 14 working days)
  and counts the repositories they name -- as `owner/repo`, as `repo#number`, and in tables whose
  first column is a repository -- then **proposes** a `repos:` block with the days each was named,
  the items cited and a purpose in the report's own words, listing words that merely collide with a
  repository name separately as probably prose. **Nothing is written without a yes**, new entries
  default to `reads: [pulls, releases]`, a re-run proposes again and never removes an entry itself,
  and the pre-flight warns when a report names a repository the project does not declare. The
  measured need: a project declared one repository, its own portal, while the release depended on at
  least seven others, and the only place that said so was the daily status report. A count on the
  declared repository alone showed several people with nothing merged; over the others the same
  people had merged work every week, so the first reading had been wrong and nobody had been told.

### Fixed

- **A confirmed proposal no longer hands back a config that will not load.** The insertion found
  `repos:` only as a line of its own, so a project declaring `repos: []` fell through to the
  open-a-new-key branch: with an inline value the entries were spliced above the key and the result
  did not parse, and in a second shape a duplicate key was produced whose last occurrence -- the
  hand-written empty list -- is the one a reader keeps, so the operator's confirmed entries were
  written to the file and then ignored by everything that read it. Silent loss of the confirmation
  is the worst outcome available to a helper whose whole contract is that the operator stays in
  control. The key is now resolved at its own depth inside `external_systems:`, an empty inline value
  is rewritten as a block list, the entries are re-indented to the file's own depth, and the result
  is parsed and checked for every confirmed name before anything is written -- a refusal costs a
  re-run, a corrupted config costs the next reading of the agenda. The block's basis and date travel
  with the entries even when the key already exists, because a reader meeting them in six months has
  to be able to tell a declaration somebody made from one a script proposed and somebody confirmed.

- **The roster lint stops firing on the generator's own output.** A GitHub login colliding with a
  declared person's short form made every repo-detail line a finding -- `- acme/app #12 Import fix
  (dee)`, which the generator writes from the author's login, reported *the short form `dee` is
  ambiguous*. An identifier before the name now rules the line out, the same position-and-context
  rule CR-150 settled on rather than a list of logins, while prose naming the person first still
  fires. The wrong-pronoun narrowing admitted any two-word Title Case phrase as a second referent,
  so `Ann reviewed the Payment Webhook and he signed off` was silenced; an article or a possessive in
  front of a capitalised pair now marks it an object, because a thing is never a candidate referent
  for `he` or `she`, while an undeclared colleague still is. The staging gate and the check shared a
  name resolver but walked two different scopes, so a project declaring its roster in a dotted
  folder passed the gate and then became a finding; both now resolve one scope.

- **A declared source preference is honoured.** A recording variant is matched on whole tokens rather
  than substrings, so `unnamed-speakers`, `unnamed` and `renamed-v2` no longer report named speakers
  -- with the unnamed capture the longer of the two, a declared `prefer: named-speakers` had selected
  the recording that contradicts it. A store's `connected:` flag is read through one reader, so the
  spellings YAML permits all count and a value that is neither a yes nor a no becomes a config
  finding rather than a quiet no.

## [1.92.4] - 2026-10-21

Wave 3: the shorter format. CR-121 and CR-148 were designed as one layout
mechanism before either was built, then implemented with CR-149 ahead of them (both
outputs render its list) and CR-150 after (its rule had to hold for what CR-148
produces). Every CR was verified adversarially, fixed and re-checked. The
verification found a lint that reported every team total as a per-person count, a
word ceiling that warned and then exceeded itself, a demo list of things not ready
to demo, and several tests that asserted the implementation's source text rather
than its behaviour and so passed against code that was wrong.

### Added

- **CR-149 -- milestones as a list, each with a date, a source and a state.** `milestones:` takes
  `name`, `date`, `state` (confirmed, proposed, target, done), `source`, `set_on` and CR-127's
  `decide_by`, `criteria` and `history`; a lone `milestone:` reads as a list of one, so the three
  readers that existed (config validation, the card, the chat post) keep their behaviour through one
  shared resolver. The card and the post render the list by date with the state on every line and
  the days left on the next one. `confirmed` without a source is shown as `proposed` and reported,
  because a reader meeting a bare date cannot otherwise tell a commitment from a proposal -- the
  measured case being a project whose further dates existed only in a plan document whose own header
  says every date in it is unconfirmed. Findings for a passed proposed date, a missing `set_on`, two
  entries on one date and a `done` date in the future. A declared milestone can no longer go missing
  in silence: two undated entries are no longer collapsed into one, an unparseable date is reported
  and shown as written instead of as *date not set*, and a list item that is not a mapping is
  reported rather than dropped.

- **CR-121 -- the card fits the project and the session.** `carry_forward.card.release_blockers:
  false` drops the *Release blockers* section and its lead for a project that ships no releases;
  carried `[blocker]` lines still appear, under *Blockers*, without the word release. An empty,
  irrelevant section trains the room to skip sections, which is the failure the card exists to
  prevent. A milestone `kind: demo` puts a **Demo** section under the milestone on its own date --
  item, shown by, state -- with *shown by* read from the line's owner and left **blank, never
  guessed**, so the room fills it and the blank is visible. The rows are the items fixed and waiting
  for a test, not every open blocker: an open blocker is not something to show at a demo.

- **CR-148 -- a compact card layout.** `layout: compact` (opt-in; `card` stays the default) produces
  four outputs: a plain-text post of at most `max_words` (default 150), the agenda as the decisions
  and the one-minute round, a facilitator document carrying the dependencies read against the data
  with no per-person figures, and the unchanged details file. The measured failure was a generated
  post of about 660 words in markdown against a project rule of three to five lines of plain text,
  with an agenda of about 1,880 words the room walked row by row and dependencies appearing twice.
  The ceiling now holds by shortening the blocker list alone -- groups preserved, an emptied group's
  heading dropped with it, the remainder a counted *and N more, in <agenda>* line -- so nothing is
  hidden without saying so; ten blocker titles of the length a real tracker produces measured 177
  words before and 142 after. A new optional `.movementmeta/` archive lets the movement reader take
  what an archiver wrote instead of calling the GitHub CLI, which makes the repo blocker table, the
  demo rows and the post's *waiting for a test* grouping reachable from a fixture and covered for
  the first time.

- **CR-150 -- the generator never aggregates by person, and a lint keeps team-facing files clean of
  it.** No generated output carries a per-person total; the details appendix still names each item's
  author for traceability, with no count per author. A digest reading a source that carries
  per-person figures says so in one line and copies none. `metrics_document:` declares the
  owner-only path, exempt from the lint, never linked from a team-facing file and never written to.
  The rule exists because the numbers mislead -- lines reward volume, closures reward splitting
  work, part of the code is written in agent sessions -- and because a person leading the meeting
  may be one of the people counted.

### Fixed

- **The per-person lint tells a person from a team, and its boundary is now bound in both
  directions.** It first accepted any capitalised word as a name, so `Mobile: 7 PRs merged`,
  `Backend: 12 issues closed` and even `Total: 40 PRs merged` were all reported as work counted per
  person -- and a lint that calls a grand total a per-person count is switched off by the first
  operator who reads one, which is the failure CR-150's own proposal 5 warns about. The subject is
  now resolved against the project's `people:` roster, which the check had never consulted; with no
  roster declared it reports nothing and says why once, rather than guessing per line. Closing that
  hole opened the opposite one, and five real leaderboard spellings went unreported: the `has` and
  `with` separators were unreachable legs of the pattern, a subject could not follow sentence
  punctuation (so a per-person count written after a team total on one line escaped), a two-word
  subject swallowed `has` and matched as a name no roster holds, a separator closing inside the
  emphasis was not matched, and `--` -- the separator this repository writes in its own prose -- was
  missing from the class. Eleven leaderboard spellings now fire and ten aggregates and owner columns
  stay clean, each one line in the test file, and the leading-identifier guard that separates an
  owned item from a count against a person is covered at last: removing it used to leave the whole
  suite green.

- **Three tests asserted the implementation's source text and proved nothing.** One checked that a
  literal layout comparison was absent from the module's text, and the bug it existed to prevent was
  reintroduced in a different spelling with the suite still green; it now asks the layout predicate
  about each layout value, which is what the renderers consult. The other two, covering the 150-word
  default and a suppressed repo table, are behaviour tests. Every fix in this release was
  mutation-tested: the implementation line each test claims to cover was broken, the test confirmed
  failing, and the line restored.

## [1.92.3] - 2026-10-21

Wave 2: the card follows the data. Both CRs were implemented, verified adversarially
against their acceptance bullets, then fixed and re-checked; the verification found a
close line that asserted a close for an identifier whose source said open, two leaks of
card behaviour into the list layout, a central requirement that was entirely missing, and
a test that could not detect what it claimed to assert.

### Added

- **CR-147 -- a carried line is re-read from its source before the card is built.** CR-141 made the
  match reliable and *suggests* a close; this one *acts*, and only on a certain close: an issue in a
  closed state, a merged pull request that names the id, a ticket marked done. A release, a chat
  word, an unmerged pull request and a merged one naming no id close nothing, and a label change
  never closes -- the certain closes run through CR-141's own precedence, so a line with any
  built-but-not-accepted key stays *fixed, waiting for a test*. The measured need was removal by
  hand: over two consecutive meetings about six of eleven dependency rows, then four of seven, were
  struck on sight by the person leading, and for most the tracker already said closed, merged or
  done. The agenda's rule is kept -- the line leaves with its basis in the header and its close time
  in the details file, never silently -- and the header names only the identifiers whose own source
  closed them, so a line naming a closed and an open id no longer announces both. A line with no
  identifier is not asserted as live from its second session on (the first session was raised aloud
  in the room, which this pass must not unmake), and a source CR-088 records as failed removes
  nothing while the header names it. Creation stays in the room: the data can close a dependency,
  never open one.

- **CR-142 -- an inference is a tracked state, and an item is closed only from its own source.**
  `*inferred: <what>*` is part of the carried-line contract: the generator reads it, an unconfirmed
  inference comes off the card from its second session with a trace, and the agenda then asks for it
  under *Confirm or drop*, owner first, naming the guess rather than the item. The state is decided
  by the marker, not by whether the line names an identifier -- most inferences (an owner, a release
  day, which items belong together) name none, and testing the identifier first routed every one of
  them into CR-147's *cannot be checked* table, where nothing asked about them again at any session
  count. A line whose own source says closed is reported closed and is not also offered for
  confirmation, so each line appears in one section and never two. `/ops check` gains an `inferred`
  finding for a decision whose note still carries the marker, naming what was inferred; it skips
  fenced blocks as the link check does, because a `#` comment inside a fence closed the decisions
  section and hid the real inference below it. The measured need: a meeting's audio was partly
  garbled, three phrases were resolved by guessing and written as facts, and two days later all
  three were partly wrong and a decision register line had to be corrected.

### Fixed

- **The list layout keeps the lines it always kept.** CR-147's head-block close line pointed at the
  companion details file in both layouts although only the card layout writes it, so a list-layout
  header printed a dead link; it now points at the agenda's own basis section there. The *cannot be
  checked* table printed an *On the card* column while the pending list was gated on the card, so on
  the list layout every row fell through to a default reading *yes -- confirmed* for a dependency
  nobody had confirmed -- a false statement about an operator's own data. The column is now printed
  only where a card exists, and each cell states its actual reason. *Aged out* no longer claims the
  row leaves the table it is printed in; `readable_sources` gates on a declared source as
  `failed_fetches` does; and SKILL.md states the first-session exception the implementation relies
  on, so the behaviour and the contract agree. A list-layout agenda was diffed against the previous
  release's generator: the only difference is the table this CR introduces.

## [1.92.2] - 2026-10-21

Wave 1 of the agenda-generator CRs: the morning run is trustworthy before anything
else is built on it. Each of the four was implemented, then adversarially verified
against its own acceptance bullets; the verification found eleven defects, four of
them blocking, and all are fixed in this release.

### Changed

- **CR-139 -- the agenda is built for the day the series actually meets next.** `build_agenda.py`
  defaulted `--date` to the next scheduled day after the newest base summary, which is only right
  when a series meets every scheduled day and every meeting is written up the same day; after a day
  nobody met it built for the skipped day and then stamped its own output STALE. The default is now
  today, or the next session once today already has a base summary -- a summary for today being the
  signal that the close-out has happened, so both runs the loop makes with no `--date` get the date
  they want. An explicit `--date` behaves exactly as before; only a past date nobody typed is
  refused, and the refusal names the date to use. A series can declare `carry_forward.skip_dates:`
  (single days or ranges, each with a one-word reason) and `meets:` as an alias for `schedule_days`;
  the elapsed-days escalation count takes skipped days out, so nothing ages on a day nobody met, and
  the header carries `Base: <summary> (last meeting held <date>; skipped: <dates>)`. Observed cost of
  the old default in a run of seven working days: one wasted three-minute build, three deleted files
  and a manual correction. Side effect worth naming: `schedule_days: [mon, tue]` was previously
  discarded in silence (no entry matched, so every weekday became a meeting day) and is now honoured,
  which fixes a silent-ignore bug on an existing key.

- **CR-141 -- the *probably closed* matcher matches on explicit identifiers, or says nothing.**
  Title-similarity matching is gone: a carried line matches only its own `#id` or ticket key, a pull
  request that names the issue, or a ticket key a chat message carries. Measured over three mornings
  on one project the word matcher was right 0 of 9, 2 of 5 and 1 of 7 times, and the false pairings
  shared a single ordinary word with an unrelated item; they no longer occur. A line naming no
  identifier is never marked, and is listed as *cannot be checked* in the details file instead.
  Closing references are read where the archived record keeps them, so `Fixes #12` in a pull-request
  description reaches the matcher at all -- the first implementation read a field no producer sets,
  and the path was dead. Every marker states its basis, chat evidence included, and the quoted
  evidence keeps the identifier through truncation. A state change is not a close: a ticket that only
  reached a built-but-not-accepted state yields *fixed, waiting for a test*, takes precedence over any
  close matched on the same line, and stays carried. A range expands only when written tight, so a
  prose dash -- this codebase's own separator -- cannot invent keys.

### Added

- **CR-140 -- a pre-flight check before the agenda.** `build_agenda.py --check` prints one table of
  every declared source as ready, stale, failed or missing, with the time behind each, and exits
  non-zero on any stale or missing one. It is what a scheduler runs: seconds, against a full build of
  about three minutes, which SKILL.md now says to run in the background. A missing report directory
  names a similarly-named directory beside it, so an overnight rename reads as stale config rather
  than a vanished source -- found three times in seven mornings, each time by a person listing a
  folder. One reader, `filename_date()`, accepts both the 6-digit `YYMMDD` the house writes and the
  4-digit form already in the wild, and is shared with the vault-report path; a name whose digits are
  not a date stays undated rather than guessed. A `current:` report's age is read in the zone
  `carry_forward.movement.tz` declares, so the check and the build cannot disagree about one report
  across the staleness boundary. A declared recording archive is resolved before the row says
  `checked`: a typo'd path is `missing`, not a source that was looked at. A failed fetch is named in
  the agenda header, not only in the fetch's own record.

- **CR-138 -- the task audit's shape lives in the skill, and the contract is bound to the generator.**
  `skills/inbox/SKILL.md` gains a `/inbox survey` section documenting what `survey.py` actually emits,
  every claim verified by running it: the five-view flag matrix, including that `--migration` never
  reads `--markdown` and that a fixed test order makes `--migration` beat `--table` beat `--undated`;
  the six-cell row whose signal column has an empty header cell; the separate three-cell forward-dated
  row with no `Godta` column; and an age cell that is a dash for every undated state, carrying a raw
  value only when the entry's own date is malformed. The script's docstring is reconciled with it. The
  contract existed nowhere before: a format with no written shape has no detector, so a surface that
  lost the code met the requirement by building something plausible instead, and the operator became
  the regression test -- twice in one day. The first implementation of this CR reproduced that failure
  one level up, with nine assertions that only checked prose was present and passed a deliberately
  falsified section; they are replaced by 32 that build a fixture vault, run the generator and compare
  the section against the printed output. Thirteen planted falsifications now each fail the suite.
  No change to `survey.py`'s behaviour.

## [1.92.1] - 2026-10-20

### Changed

- **CR-137 -- the link check sees half the files and forgives the rest (no contract change, additive).**
  `/ops check` check 11 reported clean while 163 relative links in one folder tree were broken. Two causes,
  both measured: the `LINKED` pattern read only dated files, `README.md` and `CHANGELOG.md`, skipping 127 of
  238 files (53%) -- every standards document, every rolling plan, every manifest, because it selects files
  born with a date and skips the ones that are maintained; and a fallback accepted any target that resolved
  from a folder *above* the file's own, passing 199 of 10,698 targets vault-wide. Scope is now every `.md`
  (`workflows.sweep.links.scope: dated` restores the old set) and a target resolves from its own folder only.
  Findings separate into **moved** (one candidate, relative path offered), **ambiguous** (several, none
  chosen), **dead** (no such file anywhere -- *a content finding*: the document claims a source that does not
  exist), **ancestor** (reported, not failed, so an adopting vault is not met by a wall of them) and
  **privacy** (`.handoff/` from any living document; private material from a document staged in `_outbox/`),
  whose offered fix is **removal, not repair**. Links into private material from an owner's own notes are
  counted once per run as an advisory line. `.transcripts/` is deliberately not sealed -- a summary naming
  its own raw file is the vault's provenance convention and flagging it fired 176 times on one vault.
  Report only; nothing is rewritten.

## [1.92.0] - 2026-10-20

### Added

- **CR-135 -- the ledger uses the object model (contract 46, additive).** Three optional task fields replace
  the overloaded `context:` slot: `verksamhet:` (a venture the vault declares, or absent, which is valid),
  `projekt:` (a portfolio row, prefix match) and `objekttyp:` (only when the entry is not an Uppgift).
  New `skills/tasks/task_attributes.py` validates at staging (`--validate`) and from the command line;
  `/ops check` (`hygiene_check.py`, `tasks`) reports an undeclared venture, a project with no portfolio row,
  a portfolio row no entry names and a non-Uppgift filed as a task. Vocabulary is the vault's
  (`_config/task-attributes.yaml` plus the portfolio table); the seven object types are declared in
  `ecosystem.yaml` (`task_attributes`). Report only, nothing is rewritten. The `survey.py --migration`
  worksheet from the earlier CR-135 commit is unchanged apart from a comment that now names a role.

### Changed

- **CR-128 review fixes.** `raw_archive.py`: merged bodies are compared per slot byte for byte; a merged file
  stays findable by each of its source ids; mixed pending and adopted inputs are both handled; frontmatter at
  end of file and CRLF files parse; paths with `: ` or ` #` are YAML-quoted; `summary: ""`/`null`/comment
  count as pending, shared with `/ops check`, which now reads only the head of each raw file; no `external_id`
  fallback. Tests extended.

- **CR-132 -- review fixes to the staging gate.** `resolved.py --validate` now accepts only a declared status
  word, optionally followed by a date or a delimited note (`skickad 2026-10-01`, `avskriven (...)`), so
  `draft men inte klar` and `skickad inte` are refused; `Kanonisk källa` must be a path or exactly
  `ingen (originalet bor här)` (ASCII `bor har` accepted), so `ingen`, `n/a`, `<path>` and `…` are refused;
  `Status` and the source are read from the same scope (first 60 lines, outside code fences); a bulleted or
  space-before-colon Status gets the colon-placement message; an unreadable manifest or non-UTF-8 input
  returns the JSON `{ok:false,problems}` instead of a traceback.

- **CR-127 review fixes.** `milestone.history` that is not a list is one finding ("must be a list"), not one
  per character or key. A closing day is missing only when `closed:` and `completed:` are both null or blank.
  `/tasks cancel` documented as the writer for the second finished state (`status: cancelled` + `closed:`).
  Tests for a dateless milestone, non-list or empty `history`, blank `closed:`, and å/ä/ö task text.
- **CR-131 -- review fixes.** The `avskriven` vs `hanterad` table in `outbox/SKILL.md` no longer says a reason is
  required. `resolved.py` now judges an existing outcome with `has_outcome()`, so a `## Utfall` holding only `---`
  is empty and gets `Skickades inte.`. Close step 1 re-wrapped. Edge-case tests added; CR-103/CR-120 note that
  CR-131 narrows their wording. No contract change.
- **CR-128 -- A raw transcript archived at delivery is adopted, not written again.** A client may write
  `.transcripts/<capture id>-raw.md` at delivery (`written_by:`, `inbox:`, empty `summary`). The RAW SOURCE
  ARCHIVE step now adopts it: renamed to the summary stem and filled with the body untouched (several
  recordings, one summary: one merged file, originals removed after a byte-for-byte comparison; an already
  adopted file appends to `summaries`). New `ops-base/raw_archive.py` (`find`, `adopt`). The inbox schema gains
  `raw_transcript`, `dt_filename`, `recorded_at`, `duration_sec`, `language`, `speakers`, `dt_tags`;
  `/transcript` names the summary from `dt_filename`. New report-only hygiene check `raw` in `/ops check`:
  a pending raw file older than 14 days. Contract 44 to 45.

- **CR-127 -- The ledger and the milestone record *when*.** Tasks v2 gains an optional `closed:` (the day a
  task became completed or cancelled, written in the same edit as the status; `completed:` is read as a legacy
  alias and never written; no migration). `milestone:` gains `set_on:` and an append-only `history:`
  (date, set_on, reason, source), appended by the CR-119 config review when a decision moves the date.
  Two report-only checks: `hygiene_check.py` (`/ops check`) counts finished tasks with no closing day, and
  `config_checks()` reports a milestone date with no `set_on:` or a history entry missing `reason`/`source`.
  Contract 43 to 44, `ops_config` 1.6 to 1.7, `tasks` stays schema 2.

- **CR-133 -- A sent item ages out.** `close` no longer needs a field nobody fills: a sent item with no
  `Svar förväntas på` section is closable with the offered outcome `Skickat <date>. Inget svar förväntades.`,
  and a populated `Utfall` outranks unticked boxes (reported, not a blocker; `is_closable()` already
  encoded this). New `offered_outcome()` in `resolved.py`, exposed per item in `--survey`, offers
  `Skickat <date>. Inget svar inkom inom <n> dagar.` for a sent item with an unanswered expectation older than
  `--stale-days` (30). `--survey` counts these as `ages_out`. `outbox` and `ops` SKILL.md say `/ops check`
  reports and offers, never closes. No contract change.
  Review fixes: the "no reply" offer needs at least one unticked box (all ticked is not aged out); a present
  but empty or placeholder `Svar förväntas på` section is no longer read as "nothing expected"; `--survey`
  reports `unticked_reported` per item and `unticked_with_outcome` in the counts.

- **CR-132 -- `Kanonisk källa` and a declared status are required when a manifest is staged.** The two
  existing requirements (CR-032, CR-103) move from report-time to write-time. New `resolved.py --validate
  <manifest|->` (and `staging_problems()`) refuses a manifest with no `Kanonisk källa` (a path or
  `ingen (originalet bor här)`; the author is asked, never defaulted), an undeclared status word (with the
  closest declared form), or `Status` not written `**Status:** <value>` with the colon outside the bold.
  `outbox` and `ops` SKILL.md say surfaces check before writing; `/ops check` keeps reporting and never
  rewrites. Path resolution is not checked (CR-120). No contract change.
- **CR-131 -- A *not sent* outcome needs no documented reason.** `avskriven` still requires `## Utfall`,
  but `Skickades inte.` is now a complete outcome. `resolved.py` writes `Skickades inte: <note>` when the
  status note says why and `Skickades inte.` when it does not, instead of flagging "cannot say why"; the
  `outbox` SKILL.md `avskriven` and `close` sections say the same. No contract change.

### Fixed

- **CR-135 review fixes.** A portfolio row of one or two characters now matches itself instead of never; `objekttyp` is matched case-insensitively; a non-string `verksamhet`, `projekt` or `objekttyp` is reported as a wrong type; `README.md` and the ops status page say contract 46; the tasks skill makes `--validate` a precondition of writing an entry.

## [1.91.0] - 2026-10-14

The company profile. `contract_version` 42 -> 43, `ops_config` 1.5 -> 1.6. Additive: a vault that sets
nothing behaves as before.

### Added

- **CR-125 -- `/company`: a company profile with an open contract and an optional private template.** A new
  skill and a new optional folder `<org>/_company/`: one file per facet (essence, company, offering,
  positioning, messaging, gtm, strategy, brand, public), `sources.yaml` (where the facts live, what is
  off-limits, each with its authority and the facets it feeds), `brands.yaml` (brand architecture and web
  domains; `unknown` is valid, `null` and omission are not), `AUDIT-LOG.md`, `README.md`, `exports/<target>/`
  and optional department layers. The contract is `skills/company/references/contract.md`; the two machine
  files have JSON Schemas in `docs/schemas/`. Subcommands: `init` (the plain skeleton, all nine facet files, never
  overwrites), `intake`, `check`, `build`, `export` (first target: an external search-visibility tracker).
  `company_tool.py` does the mechanical part and reports, never rewrites: stale facets, schema errors,
  locked facets without sources, credential-looking values, and with `--copies` profile files outside
  `_company/`; the judgement checks (a status claim with no recent evidence, a fact without a source marker)
  stay with the agent. The contract states what `authority` means, how `[s1]`, `s-` ids and frontmatter sources
  relate, and that `brands.yaml` is complete or `unknown`; `check` reports an undefined marker, an undeclared
  `s-` id, a `feeds` value that is not a facet, a missing required brand field, and gives a hint for an unquoted
  `no` (found by running the skill from blank paper). The same run settled where the never-say list lives
  (`## Never say` in `messaging`), how decisions are marked, which facet is the home of which fact, what a claim
  may be before it is reconciled, how an absent owner is handled, `kind: system` and `status: planned|legacy`,
  `origin_url` and `as_of` for captured pages, and `check --summary` (open items and decisions per facet) and an
  H1 display-name check. Contract section 8 lists what an overview graph needs (a `C<n>` conflict register with
  `[s-id]` sides and facets, local markers that name a register id, one decision form with an owner role, `feeds`
  that match the text, a `labels:` block for id prefixes); `check --strict` reports departures and is off by default.
  A second blank-paper run, from original PDFs, added: `coverage.yaml` (every required item of an attached question
  set answered, `na` or open, with `check --items` finding silent omissions and `company.level_map` for the set's own
  level names, no default shipped); source provenance (`curation`, `derived_from`, `decided_by`, `pages`) with the
  rules that an original beats what is derived from it, `binding` records a decision by the company, a derived
  statement stricter than any original is a dated decision, a curated tool's own rules are context, a page is cited
  as `[s-id] (p. N)` and checked against `pages`, and reviewer notes and extraction losses are listed in the README.
  A re-run of the gap analysis showed 27 % of items changing class between two independent readings, so contract
  section 9 now carries nine ordered classification rules (judge the profile not the sources; what counts as
  answered; partial carries a `remainder`; nothing stated is `decision`, `workshop` or `open` with `close_with: us`
  or `customer`; the item's answer role breaks ties; when two classes fit take the less complete one), a
  `ruleset` stamp, and `check` enforces `close_with` and `remainder`. Two independent readers then agreed on
  87 % of items under version 1 of the rules (73 % without rules); version 2 settles the six points both readers
  found ambiguous (what makes a statement the company's own, adjacent information is not partial, the first listed
  answer role decides, a fixed order of completeness, `na` needs a stated fact, the choice of `remainder` and
  `close_with`). A retest under version 2 stayed at 87 %, with the disagreements concentrated in three places;
  version 3 settles them (a conflict on one part of a multi-part item is `partial`, a sentence is partial only when it
  answers a named sub-question on its own, an owner-first item with nothing stated is `open` unless the company has
  to formulate something new, and rule 8 no longer moves an item between the gap classes). Version 3 gave 89 % agreement between two independent readers; 3.1 settles the two points
  both readers still raised (authority orders unequal sources, a `draft` source never creates a conflict, rule 8 is a
  last resort that never overrides an earlier rule) and states that a list the profile derived itself is not the
  company's statement until the owner confirms it. `ruleset` accepts a minor version. A second end-to-end run found four more gaps, now closed: `--leak-from` and `--items` read the server's answer as saved
  (it unpacked nothing before, so the leak check passed on an empty set; an empty set is now an error, and `coverage.yaml`
  is scanned as well), `check --items-from` and `required-ids` derive the required ids from `company.level_map` and
  `company.level_order` (no default names shipped), the citation form `(section: <label>)` is defined next to `(p. N)`
  and `check --strict` rejects a malformed one and a bullet that states something without a marker, and `extract`
  warns about pages that are vector drawings read as text. Bad input files give a message, not a traceback.
  Packaging the skill as a plugin found three things, now fixed: `SKILL.md` calls the script through
  `${CLAUDE_SKILL_DIR}/company_tool.py` (it was a hard-coded `~/.claude/skills/...` path; where an assistant does not
  substitute the variable the script is in the same folder), the tool looks for its schemas beside the skill (`schemas/`) before
  the repository's `docs/schemas/` and says so clearly when neither exists, and `argument-hint` lists `extract`.
  An end-to-end run from PDFs found that `company_tool.py` ignored the `company:` config; it now reads it from
  `<org>/_ops.yaml` and the vault's `_config/base.yaml` (`level`, `language`, `max_age_days`, `template`, `level_map`),
  accepts the question set's own level names in frontmatter, and `init` writes a skeleton that passes `check --strict`
  (a Touches column, the reviewer-notes heading, `ruleset` in `coverage.yaml`). New checks: `--leak-from` (question
  wording found in a profile, reported by item id and line), `where` must point at a line that exists, `ruleset` is
  required, `Touches:` must be a labelled list of facets, every decision is listed under `## Decisions`, the
  frontmatter `sources:` list covers what the text cites, and `--summary` reports the counts of `coverage.yaml`.
  `company_tool.py extract` starts from the files a company hands over: text
  with page markers from PDFs and saved web pages (the address from the page when it has one), sha256 and page
  counts, a manifest, and a list of pages that are mostly images and need rendering. A last round under 3.1 gave 93 %; 3.2 states that the answer role never overrides `workshop`
  and that `close_with: us` needs a supplied document or a public page the profile names. The skill carries **no question set and no method**: an optional template is read
  from `company.template:` (a path or an address), and without one the skill says so and stops at the
  skeleton. `ops-config` gains a `company:` block (`level`, `language`, `max_age_days`, `template`,
  `services` as key references only). `/ops check` runs the profile checks per folder and vault-wide;
  `/ops prepare` and `/preparation` read the `company` and `positioning` facets as standing context when a
  profile exists and are silent when it does not. A profile is customer data: it lives in the organisation's
  own area and is never an example in a skill or a test.

## [1.90.0] - 2026-10-13

Profiles, insights schema 3 and a themes registry. `contract_version` 41 -> 42, `schemas.insights`
2 -> 3, `schemas.ops_config` "1.4" -> "1.5". Additive: a vault that sets nothing behaves as before.

### Added

- **CR-123 -- a podcast profile, and consensus that is never a rule.** A project selects
  `profile: podcast` (default `meeting`, unchanged); `base.yaml` `profiles:` declares both, and
  `skills/ops-config/profiles.py` resolves them for every script. Under the podcast profile the unit is
  an episode (`episodes/`, role keyword `episode`, `episode_index` as an alias), section 1 is
  *Follow-up* (announcements, no owners, never tasks), the insight types are claim, practice, tool_tip,
  prediction, opportunity and quote, and each insight and confirmation records its `voice`.
  Confirmations are counted by distinct unit, not date: re-published and same-day episodes share a
  date. A claim confirmed by `consensus_threshold` independent voices and contradicted by none becomes
  `consensus` -- knowledge about the conversation, **never loaded** by `/transcript` or `/ops`, and read
  as `hypothesis` by readers that do not know it. `promotion_candidates.py` reads the profile
  (`promotable_types`, `count_by`, `promotes_to`) and lists `consensus_candidates` and
  `consensus_stale`; `/insights status` counts consensus. A confirmation adds an item with a one-line
  `note` and never extends `rationale` (every profile). Optional `Originally published:` line and
  `original_date`; optional task `kind` from the profile's `task_kinds`. `/insights migrate --profile`
  with `profile_migrate.py`: the judged remap as a plan, applied by targeted line edits, re-parsed and
  compared before anything is written.
- **CR-124 -- a themes registry.** Opt-in per project (`themes.enabled`), any profile:
  `<project>/_themes.yaml`, a `Themes:` line per summary, `themes` per insight, reuse before create.
  `skills/ops/themes.py` checks registry, summaries and insights against each other in every direction
  and counts units per quarter by original date; theme pages come from
  `/insights synthesize --themes` into `.knowledge/wiki/themes/`. `/ops process --themes-backfill`
  proposes tags for older summaries and writes after confirmation.
- **CR-122 -- link, YAML and task hygiene.** `skills/ops/hygiene_check.py`, run by `/ops check`, reports
  link targets with a raw parenthesis or space or no file, YAML files re-dumped by an agent (escaped
  letters), `_tasks.yaml` outside its enums, unknown profiles, and the CR-124 theme findings. Report
  only. A link target is resolved from the file's folder and every folder above it (vault-root links);
  task findings are one line per file, field and value; `content` and `correspondence` (CR-105, CR-080)
  are accepted as task source types. Tried read-only on one venture of a real vault: 0 findings in a
  small folder; in a large one the links found were files that had moved, and the task lines were
  source types the schema never declared. ops-base gains the rule: edit YAML by targeted edit, never load and dump a whole file.
- **CR-120 -- handled is not sent** (committed 2026-10-12, released here): the outbox status
  `hanterad` for material worked from rather than dispatched, archivable without `Utfall`, and an
  optional `Destination` field.

### Changed

- `/transcript` Step 0.5 and `/ops` Step 0.5 state that `consensus` is never loaded; the write-time
  guard takes the profile's types and voices.
- `ecosystem.yaml`: `insight_types.podcast`; terms `episode`, `profile`, `follow-up`, `consensus`,
  `theme`; `_themes.yaml` declared under `vault_conventions.per_folder`; `_insights.yaml` schema label
  `insights v3`.

## [1.89.10] - 2026-10-12

### Added

- **CR-119 — validate the configuration first.** Every generation checks the config against the project and prints
  `config` findings in the sources block and, on a card, as *Config: N finding(s)*: milestone passed or undecided past
  its decide-by, a card without a milestone, declared labels missing in the repo, reports not found or three days
  old, roster names absent from the last three rounds, unknown kinds, unmarked definitions. Prepare reviews the
  decisions since the last agenda against the config and states it in a slot that `/ops orient` tracks
  (*generated, config review not stated*). The script never edits the config.

## [1.89.9] - 2026-10-12

### Changed

- **CR-114: the movement block says which count is which.** A reader took the two "fixed, waiting for a test" rows
  for duplicates and could not place the line about label history. Rows are now *Release gap* (open, still to fix,
  fixed waiting for a test) and *All issues* (open, fixed waiting for a test, opened/closed today); the label-history
  note moves to the details file's limits.

## [1.89.8] - 2026-10-09

### Added

- **CR-118 — company standards and project definitions.** `standards:` (org config) and `definitions:` (project
  config) declare two levels with one direction of authority: a project never redefines a standard term, each project
  term is *local* or *proposed upward*, `process` writes new terms to the project file only, and promotion is a
  company decision. `/ops orient` prints both levels with counts; `/ops check` reports redefinitions and unmarked terms.

## [1.89.7] - 2026-10-09

### Changed

- **CR-117:** the *Built from* line no longer lists the recordings store. Recordings feed the daily note, not the
  agenda; listing them as *not used* read as a missing source. The `record` line stays in the sources block.

## [1.89.6] - 2026-10-09

### Added

- **CR-117 — the agenda says what it was built from.** The card opens with a *Built from* line: each source
  with its age in a word, then *Not used or stale* (undeclared, unread, two days old or more, a recordings
  store with no archive), parsed from the sources block so the two cannot disagree. The post carries a short
  version. The sources block gains a `record` line for a declared recordings store.

## [1.89.5] - 2026-10-09

### Added

- **CR-116 — report series kept in the vault are declared sources.** `external_systems.vault_reports`
  (`name`, `dir`, `pattern`, optional `current` and `owner`) shows the newest file or the stable one with
  its age, in the sources block and on the card, like repo reports (CR-114). Read locally, never fetched.
  Two daily report series bearing on an agenda had been read by hand only on the days someone remembered.

## [1.89.4] - 2026-10-08

### Added

- **CR-115 — a dispatching surface may create a missing manifest.** `contract_version` 40 → 41,
  additive. A folder with no `_manifest.md` could not record a send, be marked not sent, or be closed,
  and only a hand edit fixed it. Creating one where none exists is now declared
  (`_manifest.md` `create_missing`):
  - an exclusive create after showing the exact file, so an existing manifest is never overwritten;
  - the status is chosen by the person from `status_forms`, never derived;
  - `Kanonisk källa` is written, and `Klassificering` only at creation;
  - the body has the contents table and one timeline line, and no reply checklist or outcome.

  Afterwards it is an ordinary manifest under CR-102. The `/outbox` edge case now says the surface can do
  it, and `close` asks whether a reply is expected instead of reading the absent checklist as "none".
  The dashboard's `writes`/`never` and the dispatch step are amended to match.

## [1.89.3] - 2026-10-08

### Fixed

- **CR-107 regressions, found in its first meeting.** The card's one-minute round printed names only:
  the per-person routing CR-084 built was dropped, so everyone got the same blank question. Each row
  now carries that person's card items (blocked, waiting, decide) and a count of their other tasks, and
  the post names the order (part of CR-113). And a false *probably closed* match took a real blocker off the card; in
  card layout a blocker, dependency or decision now stays, marked.

### Changed

- **CR-114 — a blocker is a release blocker; a dependency is a person waiting; one stable source per
  status.** With labels declared, the card's *Release blockers* lists the repo's top-label issues and
  asks the room to confirm the list and the plan; carried unlabelled blockers follow. Kinds sharpened:
  a person's own pending work is a task. `reports[].current` names the path that is the status, shown
  with its age; a dated series alone is reported as having no stable source. `reports[].owner` puts the
  report in its owner's round minute. The card states it: five to ten minutes when nothing blocks.

### Proposed

- **CR-109 — one outbox folder per session.** A pre-meeting update and the recap go into the session's
  folder; a replaced file's sent copy moves to `_outbox/.archive/<folder>-sent-<date>/`. Amends CR-102's
  new-item corollary for sessions only. Also: a mixed folder's status follows its unsent part, a
  `milestone` recap section, and a `prepare` notice when a project runs `list` while `card` is available.
- **CR-110 — *Probably closed* matches on identifiers, not shared words.** The repository name and the
  ticket prefix made unrelated PRs match; match on ticket keys, `#n`, versions and paths, ignore evidence
  older than the previous note, and print why it matched.
- **CR-111 — per-chat freshness.** *Quiet* and *not swept* printed the same; the archiver records
  `last_swept` per chat and the agenda prints `quiet`, `<n> since the note` or `NOT SWEPT since <date>`.
- **CR-112 — a ticket board narrowed to the project.** `external_systems.jira[].scope` (components,
  labels), list-contains, applied wherever `.jirameta/` is read.
- **CR-113 — the card keeps the round table.** The one-minute round is the body of the card, with the
  per-person *Owed into today* table, *Nobody owes these* and *Not in this room*; the Teams post keeps
  per-person lines.

## [1.89.2] - 2026-10-07

### Added

- **CR-108 — the prepare template had no place for options or deferrals.** Five of six parts built;
  part 5 (agenda first) was already delivered by CR-106, and the *pending decisions* gap by CR-107's
  card for wired projects.
  - **A pending decision carries its options.** Each decision with more than one real answer gets a
    block under `# Reference` with options, consequences, a recommendation (or *none — the room
    decides*), who decides and since when. **A decision with only one answer on the table is a
    confirmation, not a decision**, and belongs in Status Overview instead.
  - **A fixed section for what is deliberately not on the agenda.** `## Carried, not on today's
    agenda`, same line shape as `## Carried forward`, **written even when empty** — an omitted
    section is indistinguishable from one someone forgot (CR-082's lesson). `/ops process` then
    carries any item the meeting never reached into *Next Steps*: deferring something once is a
    decision, losing it because nobody raised it is not.
  - **An agenda item links to its material** under `# Reference`, never inline between `## Agenda`
    and `## Blockers` — inline placement is what reordered the agenda to begin with.
  - **P0 offers four choices, not three:** open, **update**, regenerate, write anyway. And an update
    is not finished until every copy matches — the staged copy in `_outbox/` is overwritten,
    verified identical, and the manifest edited in place under CR-102. A staged copy that differs
    from its source is the exact failure `Kanonisk källa` exists to prevent, and nothing caught it.
  - **Template check before reporting**, extending CR-018's contract check to the agenda: report any
    heading outside `# Reference` the template does not name.

### Changed

- `core_skills_version` 1.89.1 → 1.89.2. `contract_version` unchanged at 40 — additive template
  sections only.

## [1.89.1] - 2026-10-07

### Added

- **CR-107 — the generated agenda is the card.** `/ops prepare` has said *the card comes first* since
  CR-005; the generator for wired projects never did it. Its agendas opened with an 11-line sources
  block and every carried line, so the more diligent the carry-forward, the longer the list the meeting
  read out: in one series, 13 minutes of a 48-minute standup against a 30-minute target, with two
  lines their owners did not recognise and one stale count. Opt-in `carry_forward.layout: card`
  writes **Milestone, Movement, Blockers, Dependencies, Decisions needed today, Stuck?, a one-minute
  round, Close**, and moves the sources, the full carried list, *Probably closed*, the digest slot and
  the repo detail to a companion `…-agenda-details-…` file. The chat post becomes the card.
- **Kinds on carried lines:** `[blocker]`, `[dependency]`, `[decision]`; untagged is a task, which
  reaches the card only past the escalation threshold. The list layout parses and ignores the prefix.
- **`milestone:`** (name, date or decide-by, criteria). Without one the card says the agenda has
  nothing to run toward.
- **`build_movement.py`:** the release gap over time and by area, rebuilt from issue events with label
  names from `external_systems.repos[].labels`. Three printed checks: the rebuild equals the repo's
  current state, every day shown is covered by event history, and the read is not stale for the
  agenda's date. Plus `repos[].reports`: the newest of a dated report series and its age.

### Changed

- `check` 2d: a term borrowed from another document is not plain words; carried lines carry no
  counts; unknown kinds and a card layout without `milestone:` are flagged.
- The chat post prints one repo line instead of two. `/ops orient` reads the details file for an
  unfilled digest.
- Proposal numbering: an unreleased proposal that duplicated CR-105 is renumbered CR-108.

## [1.89.0] - 2026-10-07

### Fixed

- **CR-106 — a preparation must read the task register.** `/preparation` read the triage document
  (CR-022) but never `_tasks.yaml` — the string appeared **zero times** in its SKILL.md. The triage
  doc stopped being the truth on 2026-09-07 and became a *generated view*, filtered to what has a
  date or a P0/P1. A prep built on the view saw a subset, silently. Found when a lunch prep carried
  six questions and the reader asked whether that was really everything: the register held **43 open
  rows naming the person, 15 requiring them, 9 absent from the prep** — three of them trivial,
  overdue by a week, and answerable in under a minute at the table. New **Step 2.6** queries the
  register, splits *requires them* from *mentions them*, and **states the remainder with a count**.
  The failure was never omission; a card of 24 items is useless. It was a card that gave no sign
  anything had been left out.
- **`/ops prepare` inherits the CR-005 card.** It had no card rule at all — zero occurrences of
  `walk-in`, `60-second` or `agenda-card` — so the same document type had two shapes depending on
  which skill ran. The instance that surfaced this opened with **27 lines of metadata and source
  links** before the card, in a file whose own note said the card existed so it could be read from a
  phone. Metadata now goes below the rule. Dual mode may declare its own card for the facilitator
  layer.

### Changed

- `contract_version` 39 → 40, `core_skills_version` 1.88.0 → 1.89.0. Additive.

## [1.88.0] - 2026-10-07

### Added

- **CR-080 — `/correspondence`, the email half.** The shape was declared in contract 38; this
  builds it. A two-way thread with a person, recorded as a **living** document appended to newest
  first, where a transcript is frozen. Three rules that each exist because flattening them loses
  information: **no participant list** (a thread has a sender and recipients per turn, not a cast);
  **cc is informed, not engaged** and may not own an action item (CR-015 applied where the evidence
  is actually present); and **the raw wire form is not kept** — `.transcripts/` is for transcripts,
  and writing a pasted mail there is a finding, not a convention (decision 6, answered 2026-10-01).
  Routing inverts the meeting table's default: **the subject of the thread decides the folder, not
  the sender.** The gate asks exactly one question — new file or update of an existing one — because
  a wrong merge corrupts two records silently while a wrong split is visible and cheap to fix.
  **The calendar half stays deferred.**
- **CR-104 — `/ops project close`.** `project new` registers a project in four places; nothing
  unregistered it, so the register kept claiming a project was live long after the work moved or
  stopped. Read-only by default, every write confirmed. **Reports the open surface first** — open
  task rows with owners and ages, unresolved outbox items, register rows, rolling-plan rows — because
  a project whose ledger holds eleven open P1s is not closed, it is abandoned, and the report is what
  makes the operator say which. Then offers the tombstone, unwinds the `registry:` block in reverse,
  and **asks for the evaluation without ever writing the judgement**. Not an archiver, not automatic,
  not a status field.

### Changed

- `contract_version` 38 → 39, `core_skills_version` 1.87.0 → 1.88.0. Additive: no existing key
  changes meaning.

## [1.87.0] - 2026-10-01

### Added
- **CR-105 — incoming material is `content`, not a meeting.** A vendor's weekly report had been
  processed into a project's `meetings/` folder as a meeting summary; it was the thirty-third
  non-meeting in that one folder. Reports, audits and newsletters had all borrowed a declared
  `meeting_type` whose config names a facilitator and participants neither of them has. The error
  is invisible in the artifact and only shows in aggregate: the folder that answers *"what did we
  meet about?"* answers with events that never happened. Adds the `content` term (sv `underlag`),
  `filename_keywords.content`, an `/inbox` classification row so the `email` type step 1 already
  detected stops leading nowhere, and the `/ops process` content variant — sender not participants,
  our owners only, and **not** `meetings/`.
- **CR-080 — `correspondence` is a third shape, and raw email is not kept.** Revived after being
  blocked since 2026-09-24 on decision 6 (where the raw form goes, deliberately left open so an
  implementation would not settle it by default). **The default settled it anyway:** a three-thread
  exchange with an external consultant was written to `.transcripts/` with `type: raw-transcript`,
  silently widening a seal meant for the user's own recordings to cover someone else's private mail.
  Answered: the record keeps sender, recipients, timestamps and thread key; the wire form is
  discarded. Consent does not transfer — a recording is made by the user, of a meeting the user was
  in. Adds the `correspondence` term, its filename keyword, a second `/inbox` row, and the `/ops`
  variant: **turns with time and direction, never a participant list**, only `from`/`to` may own an
  action, and raw mail never enters `.transcripts/`. Calendar half still deferred.

### Changed
- `contract_version` 37 → **38**. Additive: clients that do not know `content` or `correspondence`
  are unaffected.

### Notes
- Forward only. Files already written as meetings are not renamed by the skills; a vault may
  migrate its own on its own terms.
- Found while applying CR-105: `content/` is often already taken and means the opposite (material
  *we produce*). The term names the artifact, not the folder — `reports/` is the fallback.

## [1.86.0] - 2026-09-28

### Fixed

- **`resolved.py` (CR-103): two bugs found by its first read-only run on a real outbox.** The
  destination showed the manifest's free-text `Projekt` field as if it were a folder
  (`<goa-… (action …); used by …>/.archive/…`); it now lists only folders that exist -- the project
  named by the field's leading slug, and contacts named before any parenthesis -- and says
  "`/outbox close` asks" when there are none. And an undeclared status such as `ej skickad` ("not
  sent") was answered "did you mean `skickad`?", the opposite; a negated word is never suggested.

### Added

- **What was never sent gets filed too; a replaced draft goes to `.archive/` (CR-103, contract 37).**
  A draft rewritten and restaged stayed in `_outbox/` marked ready beside the version that was sent,
  and withdrawn items (`avskriven`) could only be closed one by one.
  - **`/outbox close --all-resolved`** (and `close --all` = both batches) closes every withdrawn item
    in one pass. The plan comes from a new stdlib helper, `skills/outbox/resolved.py`, which prints
    it as JSON or `--text` and **moves nothing**; the skill moves after confirmation.
  - **A superseded draft** -- a withdrawn item whose status note starts with the declared form
    `ersatt av <item-name>` (logical `superseded_by`) -- is filed to the contact or project folder's
    `.archive/<YYMMDD>-<subject>-superseded/`, not beside the correspondence, with `Utfall`
    *Ersatt av <item> (<its status>)*, and one timeline line appended to the replacing item (an
    append CR-102 permits). A replacing item that cannot be found is reported, and the draft is
    closed as an ordinary withdrawn item. Nothing is deleted.
  - **`close` records where an item came from** (``stängd från `_outbox/<name>` ``), so a draft
    closed later still finds a replacing item that was closed and renamed first.
  - **Declared status words only.** The manifest's status vocabulary is now in the contract
    (`status_forms`); staging writes `draft` or `klar-att-skicka` and nothing else, and `/ops check`
    reports undeclared words ("redo att skicka") with the closest declared one, never rewriting them.
  - `tests/test_cr103_resolved.py`: 13 tests.

- **A manifest that already exists is edited, never regenerated (CR-102, contract 36).** A skill
  session rewrote a staged `_outbox/` manifest from its template seconds after the item was sent, and
  the dispatcher's `Status` was gone. `/ops` said *never write* `status`; nothing said *keep* it.
  - `vault_conventions.manifest_edit_in_place`, level invariant: change only the lines you mean to,
    carry the dispatcher-owned fields through verbatim, read immediately before writing and stop if the
    manifest changed, and treat a past-draft field block as settled.
  - `/ops` staging and the `/outbox` schema state it; the sweep's outbox-aging check reports a sent
    item with no status where the dispatcher keeps a record of what it posted.

- **A generated agenda is a draft until its digest is read (CR-101).** An agenda was reported as done
  while missing most of what the room needed.
  - **No roster, said:** the round prints *No roster* naming the file, and the attendees under
    `meeting_types.<type>.participants` where present — never used as rows. `/ops check` 2c reports it.
  - **Digest slot:** chat messages since the note leave a marked section; `prepare` Step P0 must read
    them and replace the marker with facts, not quotes, before calling the agenda done. `/ops orient`
    reports *generated, digest not filled*.
  - **Pull requests and releases** are read where `reads:` declares them: merged, awaiting review with
    age, opened, closed unmerged. The skip note means neither issues nor pulls is declared.
  - **Closure evidence can be contradicted:** the newest match decides, a negative cancels an older
    claim, a merged PR or release outranks chat, and the evidence shows its date and time.

## [1.85.0] - 2026-09-27

### Added

- **A person's promotion review, recorded and honoured by compile (CR-100, contract 35).** CR-098
  showed promotion is a reading task (gates 55 -> 39 groups, reading 39 -> 11), and the reading left
  no trace. `_insights.yaml` entries gain an optional `promotion_review` block (decision, date, by,
  group, group key, split_from, reason) that a dashboard's review surface may write -- **that block
  only**; compile stays the only writer of `confidence`.
  - **`skills/insights/promotion_candidates.py`** computes Pass 2's arithmetic once (candidate
    filter, type, tag gate, threshold, distinct dates, single-session) and prints candidate groups
    with a stable `group_key` and a `review_state` (`unreviewed | approved | rejected | stale`). It
    never judges, splits or writes. Groups are connected components of the tag gate, so a candidate
    is never lost to file order; splitting stays the judged step it already was.
  - **Compile Pass 2 step 3a** honours a review while its key matches, and **still runs the
    contradiction check on an approved group**. A changed or added member makes the review stale; a
    split is valid only against the group it was split from (`split_from`), so a newcomer that
    reverses the claim cannot be approved by an older review.
  - Two optional keys: `promotion_review: optional | required` and `insight_topic_tags`.
  - Measured on one mature vault: 111 folders, 56 candidate groups (6 single-session), largest 9.
  - Also corrected the lifecycle summary, which still said `confirmation_count` is the group size;
    it has been distinct dates since CR-098.

### Fixed

- **Backlog detection: a summary in a sibling folder counts (CR-099 correction).** Step 2 excluded
  a dated `.txt` only when a `.md` with the same date prefix sat in the **same** directory. A project
  that keeps raw material in `transcripts/` and summaries in a sibling folder had every processed file
  flagged -- 38 on one vault. The exclusion now looks in sibling directories too. Found by CR-099's
  own verification step (inspect flagged files by hand).

## [1.84.0] - 2026-09-26

### Fixed

- **Rule promotion checks the claim, not more tag arithmetic (CR-098).** Inspecting the first
  candidates CR-094 made possible, only one of the ten largest groups was a rule. The rest failed in
  three ways no tag or date rule separates: a topic tag (`seo`, `payments`) grouped different claims;
  a decision and its later **reversal** grouped tightly, and the earliest — the revoked one — would
  have become the rule; and one session's entries counted as independent confirmations. Measured
  first: requiring two shared tags always, or two distinct dates, removed a genuine cluster and kept
  both bad groups. Pass 2 now ignores topic-only tags, splits mixed groups before the threshold,
  runs a **contradiction check** before promoting (supersede the older entry, or report
  `needs review`), skips a one-date group as `single session`, counts confirmations by **distinct
  dates**, and reports every skipped group with its reason. Expect single-digit promotions per run.
- **`/analytics backlog` stops counting correct structure as debt (CR-099).** On one vault the
  orphaned-folder check was wrong nine times in ten (241 flags, 19 real): 170 were subfolders of a
  project whose CHANGELOG sits at its root, 67 carried a `_manifest.md`. The `.txt` check was worse,
  ~97 % false: extension plus date cannot tell a queued transcript from raw material kept after
  processing. Detection now excludes an ancestor CHANGELOG (4 levels), a `_manifest.md`, a dot path,
  a sibling summary with the same date, an archive-named folder and a dormant directory; the insight
  gap check applies the ancestor and manifest rules and needs 2+ transcripts. The report prints
  **flags raised and flags after exclusions side by side**, with the counts by cause.
- Two uses of removed commands the terms check could not see, because they sat in a code block and a
  YAML comment. `check-terms.py` now also looks for the commands removed in 1.81.0 in every skill file
  — code and comments included — allowing only lines that say the name changed.

### Changed

- **One messaging role, several implementations (CR-081).** The messaging client component states
  its archive as a pattern, `<venture>/.<provider>chats/`, with `.teamschats/` the one instance; a new
  channel names its provider in its folder; `external_systems.chats` stays generic. Left open on
  purpose: whether a personal channel sits per venture or per person. Documentation only.

## [1.83.0] - 2026-09-26

### Changed

- **Analytics snapshots live in `.analytics/`, not `_analytics/` (CR-097, contract 34 — not
  additive).** By CR-034 an underscore means *read in everyday work*; the snapshots are read on
  demand by the dashboard and the user, and no skill reads them. The folder predates the rule and
  was listed among its underscore examples without being tested against it. A dot also keeps the
  snapshots' `YYMMDD-*.md` names out of every folder walk by rule, where `/analytics` needed an
  explicit exception not to count its own output.
  - `/analytics` writes to `.analytics/` (archive `.analytics/.archive/`), and on its first run
    offers to move an existing `_analytics/` — never writing to both.
  - `vault_conventions` declares `.analytics/` as a DORMANT dot surface; `output_artifacts` and the
    prefix convention's underscore examples no longer name `_analytics/`.
  - Readers fall back to `_analytics/` for one release.

## [1.82.0] - 2026-09-26

### Fixed

- **Insights could land outside the list and vanish (CR-096).** `next_id` is a top-level key that
  follows `insights:`, so an entry appended at end-of-file lands after it — either breaking the
  parse, or parsing cleanly while every reader skips it. One such entry went unseen for a day. Writers
  now add entries inside the list, before `next_id`, and **re-read the file to assert the list grew**;
  `/insights migrate` recovers orphans from the raw text, before any `next_id` repair, and reports
  them. A vault scan at release found 0 orphans in 112 files.
- **The rule layer could never fill (CR-094).** Promotion required ≥60 % word overlap between
  summaries; in a 2 585-entry corpus the highest overlap anywhere was 0.50, so 5 rules existed and the
  rules-walk in `/ops` and `/transcript` loaded an almost empty preamble. Grouping is now same type,
  two shared tags (or a shared primary tag), and **semantic agreement on the claim, judged** — the
  summaries are model-written and paraphrase by nature. Measured on the same vault: 58 candidate
  groups under the new gate, against 0 under the old one.

### Added

- **Roster candidates from recurring name flags (CR-095).** `/insights compile` Pass 1 reports every
  name flagged twice or more across folders that no `people[]`, `team[]` or contact resolves — a
  printed report, never a config write, since a roster entry is an identity claim a person must make.
  The flag family is matched by tags in both languages; the measured vault logged it mostly in
  Swedish. Before this, 98 flags over four months had no reader and the roster stayed empty.

## [1.81.0] - 2026-09-26

### Added

- **The round shows each person's last track, and the balance across tracks (CR-090).** CR-084
  handed each person's track on from the previous note, but only when a project did **not** declare
  `tracks:` — the projects that care most about the axis got a blank column every morning.
  - With `tracks:` declared, the *Track* column stays blank (it is stated in the room) and a
    separate **Last track** column shows what the previous note recorded, marked *(carried)*. Only a
    value matching a declared track is carried; an area or free text is dropped, keeping CR-084's
    fix intact.
  - One **balance line** above the round counts the last session by declared track, **zeros
    included**, and asks about an empty one: *"website and offboarding had no one. Intended, or
    unbalanced?"* A question, never a verdict.
  - `carry_forward.balance_window: N` counts the last N notes instead of one. Default 1.
  - A note with no round table gives neither, and the sources block prints `round … not recorded`
    rather than an empty column that looks like a quiet day.
  - `tests/test_cr090_track_balance.py` — the five verification cases, end to end.

### Fixed

- **A carried track kept in a note was never handed on again.** The agenda writes `web app
  *(carried)*`; a note that kept the prefill carried it verbatim, and reading it back stripped the
  mark but left a stray `*`, so the value matched nothing. The mark is now stripped with its italics.
  Affected CR-084's hand-on as well as CR-090.

### Removed

- **CR-089's one-release command aliases.** `/ops brief`, `/ops lint`, `/ops sweep`, `/ops projects`,
  `/outbox archive`, `/inbox process`, `/insights normalize` and `/tasks show` are no longer
  recognised; each skill names the new subcommand instead of running the old one. The components and
  the vault that invoked them moved in 1.79.0–1.80.0.
- The `dashboard_refresh` removal notice: the key is now simply ignored, and `/ops status` reports it
  as unknown.

## [1.80.0] - 2026-09-26

### Changed

- **A convention's middle level is `standard`, and the block is `conventions` (CR-092, contract
  33 — not additive).** CR-089 gave *rule* to the insight lifecycle (hypothesis → rule) and called
  the contract's rules for the vault conventions, but two uses survived inside the contract: the
  block key `vault_conventions.rules` and the middle level `rule`, carried by 11 of the 18
  conventions. A reader of the conventions page and a reader of `_insights.yaml` met the same word
  meaning two things, and `terms:` could declare only one of them.
  - `vault_conventions.rules` → **`vault_conventions.conventions`**; orientation `sources:` paths
    follow. Convention ids are unchanged.
  - Level `rule` → **`standard`**: *holds generally; exceptions must be named and justified*.
    `invariant > standard > guideline`; nothing else in CR-037 changes.
  - `standard` added to `terms:`.
  - **Readers of an older contract accept the old key and value for one release.** This repo's own
    contract may not: `check-components.py` fails on the key `rules` or on any level outside
    invariant / standard / guideline. `tests/test_cr092_conventions.py`.
- CR-089's one-release command aliases are **still in place** in this release: removing them waits
  on the components and machines that have not moved to the new names yet.

## [1.79.0] - 2026-09-26

### Changed

- **One term per concept, and the loop's verbs are the commands (CR-089, contract 32 — not
  additive).** The loop page, the commands and the artifacts used three vocabularies for one
  sequence, two verbs meant two things each, and nothing compared a SKILL.md to the contract — which
  listed six `/ops` subcommands while the skill documented nine, and the landing page published the
  six.
  - **`terms:`** in `ecosystem.yaml`: one entry per concept — English identifier, localized form,
    the loop step that produces it, the filename role keyword, the legacy keywords still read, and
    phrases to avoid. A localized word not declared there is drift.
  - **Loop steps renamed** `archive` → `fetch`, `agenda` → `prepare`; every step's `command:` names
    a command, never a script path.
  - **Subcommands renamed to the loop verbs.** `/ops brief` → `orient`, `/ops lint` → `check
    <folder>`, `/ops sweep` → `check` (`--vault <scope>` for a subtree), `/ops projects` →
    `project list`, the default is also `/ops process`. Freed verbs: `/insights normalize` →
    `migrate`, `/inbox process` → `route`, `/outbox archive` → `close`, `/tasks show` → `list`.
    **Every old name works for one release**, printing one line naming the new one. `help` on every
    invocable skill.
  - **`/ops status` shows each project's resolved config**, key by key with the layer it came from,
    validated against `schema.md` — the one place to see what every project is configured to do.
  - **Filename role keywords are English in every language, forward only.** New files are
    `YYMMDD-summary-…` and `YYMMDD-agenda-…`; the description keeps the working language and å/ä/ö.
    **No existing file is renamed**: `samtal`, `förberedelse`, `preparation`, `sammanfattning` and
    `möte` stay readable to every reader. A declared `note_suffix` / `agenda_suffix` always wins.
  - **`rule` stays with the insight lifecycle**; the contract's rules are conventions.
  - **Registry in loop order**: inbox, preparation, transcript, ops, outbox, tasks, handoff,
    insights, analytics, update-skills. `/ops`, `/transcript` and `/preparation` keep their names,
    declared as command names.

### Removed

- **`daily-dashboard` retired.** No recent output on the vault measured, yet seven skills referenced
  its refresh step. `workflows.post_processing.dashboard_refresh` is read for one release with a
  removal notice, then ignored. Existing dashboard files are left for the operator to retire.
- **`md2pdf` moved out of the suite**, to a personal skill repository: no loop step, and no other
  skill read it. `--outbox` still writes a manifest per the contract.
- **`/tasks migrate` removed from the contract.** Declared since the first contract, documented
  nowhere in the skill — the new subcommand check found it.
- `_PLAN-*` dropped from the prefix convention's examples: root shortcuts are not structure files.

### Added

- **`scripts/check-terms.py`**, run by `check-ecosystem-alignment.sh`: every SKILL.md subcommand
  heading against the contract (and back), and no `avoid:` phrase in skill prose, the README or the
  skills comparison. `tests/test_cr089_terms.py`.
- The alignment check reads the **live landing page's `/version.json`**. It used to read a mount of
  the retired Flask build and reported `[OK]` against a site nobody was served; the first run of the
  new check found the live site two releases behind.
- The README skills table is now compared with the contract's count, not just printed.

## [1.78.0] - 2026-09-25

### Added

- **An archive says when it was last fetched, and whether that worked (CR-088, contract 31).**
  `STALE — older than the note` could not tell three states apart: nothing happened, the fetch never
  ran, or it failed on an expired login. Once fetching runs on a schedule the last is the usual way a
  source goes stale — and the one re-running does not fix.
  - Each archive root (`<venture>/.teamschats/`, `.githubmeta/`, `.jirameta/`) carries a
    `_fetch.json`: last attempt, last success (kept across failures), result
    (`ok`/`partial`/`auth_required`/`error`/`timeout`), a one-line detail, host and tool.
    **Written by the fetcher**, so a run started by hand records itself exactly as a scheduled one.
  - **Readable although its folder is not**: timestamps and a status, nothing from the source. A
    reader opens this one file by name.
  - `build_agenda.py`: every archive-backed sources line carries its fetch status; `STALE` carries the
    reason (`STALE — fetch failed 06:30: login required`); a source fetched successfully since the
    note is **current even with no newer snapshot**; a missing record prints `fetch not recorded`,
    never omitted. An unknown `result` reads as `error`.
  - `/ops brief` reports any source whose result is not `ok` once, first, under `Fetch problems`,
    and lists each archive's fetch status beside its snapshot dates.
  - `tests/test_cr088_fetch_record.py`: helpers, plus the three states run end to end through both
    scripts.

## [1.77.0] - 2026-09-24

### Added

- **A session that was recorded and never written up (CR-087).** Two series met one morning, both
  were recorded, neither was processed — and `/ops brief` reported both loops as healthy: newest note
  yesterday, chain intact, next agenda not generated. **Every line was true.** The one fact that
  mattered was not on the page, because nothing the brief reads knows a meeting took place: it reads
  notes, agendas, archives and the outbox, and a recording lives in none of them.
  - **The cost is the next agenda**, not the missing note. Built from the newest note, it silently
    skips a session, re-raises what that session closed, and carries none of what it opened.
  - `external_systems.transcripts` declares the store, with **`match` deciding which recordings
    belong to this series**. That filter is what keeps the check usable — a store holding every
    meeting someone records would otherwise fire every morning and be ignored by the second week.
  - `/ops brief` prints `recorded 260924 — 2 recording(s), NO NOTE` directly under the newest note,
    and **lists every candidate without choosing between them**. Choosing among duplicate recordings
    stays a human judgement.
  - `build_agenda.py` stops before building over an unprocessed session, naming the recordings.
    `--skip-unprocessed` builds anyway, so **skipping is a decision on the record, not an accident**.
  - **Nothing fetches.** The script reads a declared archive or is told by its caller via
    `--recorded`. A guard that sometimes reached the network would cost the property that makes the
    offline path trustworthy: an agenda generates with no credential and no connectivity.
  - The CR's own open question — *where does a script that calls nothing learn a recording exists* —
    was written into it before implementing rather than discovered during.

## [1.76.0] - 2026-09-24

### Added

- **The agenda states its sources, checks what it carries, and hands the track on (CR-084).** One
  morning, one series: **items already done led the agenda** — a fix deployed, a change live, offline
  discussions moved into the tracker, each visible in the repo or the chat, and carried anyway
  because carry-forward was never compared with anything. An item one session old sat above the
  round. The track column was empty although the previous note recorded it on every line. The
  ticket-system status was **absent entirely** — its archive exists (CR-074) and nothing read it. The
  round had the wrong people. **And nothing on the page said what the agenda was built from.**
  - **Sources block, first.** One line per declared input with its freshness. `STALE` and
    `NOT DECLARED` are printed, never omitted: **a missing source that announces itself is honest; a
    silent one looks like an empty result.**
  - **`from_jira()`** reads the `.jirameta/` archive on the same contract as the repo reader —
    archive-only, honours the declared scope, never reaches the network.
  - **`probably_closed()`** separates carried items the sources say have moved, with the evidence and
    where it came from, under *Probably closed — confirm*. **It never drops one.** A human confirms
    in the room and the next note records the close; a machine that closes items silently is worse
    than one that repeats them.
  - **The track is handed on, not re-asked.** Filled from the previous note's round table first, then
    `people[].track`, and marked *(carried)* so the room confirms in a word. **`areas` is no longer
    read for it** — an area is what somebody works on, a track is the axis the round runs along, and
    that substitution was the defect rather than a shortcut.
  - Two lint reports, never fixes: a roster that does not match who actually attends, and a carried
    item whose only identifier is vault-local — it leads the agenda and is skipped every session
    because its owner cannot resolve what it refers to.
  - `/ops help` and `/ops brief` print **what the skill does versus what a project configures**, so a
    second user can tell which half is theirs.

- **Creating a project, and registering it where it must be found (CR-086).** No skill created a
  project, so folder shape was copied by eye and several registers updated by hand — and during the
  session that prompted this, **a parallel session had already written one of the rows.** That is not
  a discipline problem; it is what happens when a register has no code path.
  - **`/ops project new`** scaffolds five artefacts, seeding the roster **from the organisation's
    declared `people[]` rather than re-typing it** — a hand-copied roster is where a misspelling
    enters and then resolves to nobody. Refuses on an existing folder and asks about near-names.
  - **`registry:` is declared at both layers and merged by the config chain.** A vault may hold a
    cross-venture portfolio and each organisation its own index; a project appears in every register
    the chain resolves. **An organisation without an index is not misconfigured** — it has one.
  - **The skill fills name, venture, type and status; the judgement columns are left marked.** The
    division is about what can be *known*: a role column can legitimately hold a question, and a
    skill filling that cell would turn a question into an assertion.
  - **Registration is idempotent** — an existing row is verified, not rewritten. This is what makes
    two sessions harmless rather than merely unlikely.
  - **`/ops prepare` checks for an existing preparation** before writing. The agenda path already
    refused to overwrite; the hand-prepared path had no equivalent, and a second prep is
    indistinguishable from the first until someone opens both.
  - **Sweep check 10:** a project folder with an ops config and no row in any declared register.
  - Graduation of a plan row into its own project annotates it **in every plan that carries it** —
    moved, linked not copied. A row copied rather than linked becomes two rows that disagree within a
    week.
  - **Pre-phase of a track stays a README convention.** One known instance; a lifecycle declared on a
    single case is a guess.

## [1.75.0] - 2026-09-24

### Added

- **`/ops` archives its source transcript, and the contract has one definition (CR-085).**
  `/transcript` has archived the verbatim input since Step 2.5 — `.transcripts/<stem>-raw.md`, a
  back-link in the summary, one confirmation line, a read-back lock. **`/ops` never did**, although
  it is documented as a superset of `/transcript`. A meeting processed with `/ops` produced a summary
  with no way back to what was actually said, and **the absence could not announce itself**: the
  summary looks complete either way.
  - **The fix is not a patch.** Copying the step into `/ops` would reproduce the cause — the contract
    was written in one skill instead of the shared base, so there was no single definition to
    inherit. It now lives in `ops-base` as RAW SOURCE ARCHIVE; both skills point at it and neither
    restates it. A grep finds one definition and two references.
  - **One input, several destinations.** A session covering separable subjects may feed several
    folders. Frontmatter gains `summaries:` (the list) and `disposition:` (how it was split and why),
    with `summary:` kept as primary. **One raw file per input, never one per summary** — the input is
    what happened; the summaries are readings of it. A part routed to a frozen snapshot is named in
    `disposition:` and never linked, because such a snapshot carries no links in either direction.
  - Where the input came from a transcript store, the frontmatter records its **document id**,
    filename, duration and variant. Without the id the archive proves only that something was said.
  - **`.transcripts/` is now declared in `vault_conventions`** (contract 27 → 28). It had been in use
    and read-blocked since Step 2.5 was written, and the rules block already named it as a folder
    walks must skip — but it was never a declared path, so `check-components.py` refused the new loop
    output. **Undeclared is not the same as unused; it is unreadable to anything that checks** — the
    same failure shape this CR set out to fix.
  - `working_loop` now lists the raw archive in the after-meeting step's `produces`, so `/ops help`
    renders it and the components check validates it.

### Proposed, not implemented

- **CR-086 — creating a project and registering it.** No skill creates a project, so folder shape is
  copied by eye and several registers are updated by hand; during the session that prompted this, a
  parallel session had already written one of the rows. Proposes `/ops project new`, a declared
  `registry:` block where a hand-written register goes through **propose** (it carries judgement a
  skill cannot know), graduation of a plan row into its own project, a duplicate check before
  `prepare` writes, and a sweep finding for an unregistered project. **Idempotent registration** is
  what makes two sessions harmless rather than merely unlikely. Four questions left open deliberately.

## [1.74.0] - 2026-09-24

### Added

- **`documentation_owner` on every component (CR-078).** The routing question — *where does
  this fact get written* — had no declared answer, so it was answered by whatever was convenient
  and the same fact ended up in two places that drifted apart. Declared per component:
  **`this_repo`** for the skills and the landing page, **`external`** for the seven tools with
  their own repos and their own commits.
  - **The test for anything new:** if this behaviour changed tomorrow, which repo's commit would
    change it? That repo documents it. If it is not this one, this repo links and does not
    explain — owning it means maintaining it forever.
  - **Why it needs saying out loud:** the tempting move is one page covering everything a new
    user meets, because that is what they experience. But a page spanning three components can
    only be maintained by whoever notices all three changing, which is one person. **A user's
    experience being continuous does not make the ownership continuous.**
  - **Standing question added to the release process:** documentation for a workaround preserves
    the workaround. A fixed defect deletes its own documentation; a documented one acquires a
    constituency. Where a doc does describe one, it says whether the thing is being fixed.
  - Nothing existing was moved or rewritten. This governs what is written next.

### Decided, not implemented

- **CR-079 (starting a vault from an existing history) is HELD.** The vault side is meaningless
  until there is something to import, and what a capture product can actually export is still
  unknown. Building the receiving end against an assumed format fixes its shape before the
  sending end exists. **What unblocks it is not code:** find out what the product's interface can
  already export, and in what form. The `.ephemeral/`-into-`_inbox/` question it answers stays
  settled either way — an import is neither scratch nor queue, so it is a third surface.
- **CR-075 (Teams recordings into the inbox) is DORMANT.** Everything on this side is understood
  and tested; the blocker is two Graph scopes an administrator must grant, and today's need does
  not justify the ask. Nothing decays while it waits — the scope table records what returns 403,
  tested against a live chat, and the request is already written if the need sharpens.

## [1.73.0] - 2026-09-24

### Added

- **`orientation` in the contract — what a person needs before the loop makes sense (CR-077).**
  Two onboardings on consecutive days produced the same questions, and **none of them were about
  the loop**: what inbox and outbox are, why some folders start with a dot, where a session
  starts, when to resume and when not, how to paste something safely. The guide taught the
  *sequence*; every observed failure was about the *substrate*. A person cannot run the loop
  before they can read the room.
  - Eight entries, each carrying **the question as asked** rather than a topic heading — the
    wording is the evidence, and people recognise their own question faster than a category.
  - **Declared once, rendered by README, the landing page and `/ops help`, never restated.** The
    `working_loop` rule for the same reason: a hand-written copy in a help command is the one
    most likely to go stale and the least likely to be caught, because help is read precisely by
    people who cannot tell it is wrong.
  - Two entries fix rather than document: *structure does not have to be right from the start*
    (the paralysis that stalled a real session), and *correct data with an instruction, not by
    editing the file*.

### Changed

- **`/inbox` routes an `idea` to an `_ideas.md` instead of leaving an orphan.** The
  classifier already recognised `idea`; the target column said *"None (already saved)"*,
  so an idea captured through the skill became an inbox item nothing ever looked at again.
  It now appends **one line, verbatim**, to the nearest `_ideas.md` — the project's if the
  content names one, the organisation's if it has one, otherwise `_inbox/_ideas.md` as the
  default. No inbox item, no frontmatter, no archive cycle.
  - **Never creates an `_ideas.md` that does not exist** — falls back to the inbox default.
    New surfaces are the owner's decision.
  - **Never routes an idea into a task ledger, an issue tracker or a changelog.** These
    files exist precisely because they have *no* automatic input into project work; an idea
    becomes a task only when the owner writes it into `_capture.md` themselves.
  - **Does not ask which file** when the content places itself — a confirmation prompt costs
    more than the filing saves, and the whole value of the surface is that writing is free.

- **One way to make an agenda (CR-082).** A user asked for the preparation for a recurring
  standup in a wired project and got an agenda they did not recognise, under filenames that did
  not name the project. Two causes, and only the first was the operator's: the subcommand was
  offered, accepted and never run — and **running it would not have produced the right agenda
  either**, because the skill described three ways to make one and they disagreed.
  - **New Step P0 in `prepare`:** resolve `carry_forward` first. Wired → `build_agenda.py`
    writes the agenda, and P3's template is not used. Not wired → P1–P5 as before. Hand-writing
    the agenda in a wired project silently drops the carried-forward block, the round from the
    roster and the *Since the last standup* block — the agenda looks complete and is missing the
    half that comes from outside the room.
  - **The path is announced before anything is saved**, so a hand-written agenda in a wired
    project cannot happen silently.
  - **The facilitator contradiction is resolved:** `prepare` drafts the sheet, the facilitator
    owns it. A draft is judgement offered, not judgement made — it is the one artifact whose
    value comes from a person having disagreed with it.
  - **`/ops lint` reports an `agenda_suffix` that does not name its project.** An agenda leaves
    its folder routinely — staged, attached, forwarded — and a generic filename then says nothing
    about where it came from. Reported with the rename offered; never renamed implicitly.

- **`external_systems` resolved from the wrong folder (CR-076).** `config()` found
  `carry_forward` by walking up, then anchored `external_systems` to *that same folder* and read
  only its own config. A project declaring the loop in its own config and its chats one level up
  lost the block entirely — **and the miss was silent**, because an empty block renders as a
  section with nothing in it rather than as an error. `external()` now walks the chain like every
  other key, and an undeclared block is now stated in the run summary rather than rendering the
  same as a quiet week. `project_brief.py` imports `config` and is fixed by the same change.
  *(Checked against a live vault after the fix: no folder there was actually affected — the
  change is correct and, there, latent. Recorded in the CR rather than claimed as a recovery.)*

- **No instructions outside the repo (CR-083).** CR-026 created a private companion folder in
  the vault because early CR specs carried real names as evidence. The split was about privacy
  and it was right; it had since drifted into holding **process** — a README with the guard setup
  and status discipline, and generated skill proposals written where no session reading the repo
  could find them. **Two places saying how to work is one place too many.**
  - The guard setup and CR status discipline move into `docs/RELEASING.md`; the private README
    shrinks to *data for the pre-push guard; no instructions live here*.
  - **`/insights propose` now writes to `docs/proposals/generated/`** — in the repo, gitignored
    until reviewed, written **name-free** like every CR since CR-047, and scanned by the pre-push
    guard on the way out. This reverses CR-028's *never inside the skill repo*: a proposal is an
    instruction, and an instruction belongs where the skill lives.
  - **The evidence rule is unchanged.** Audits, full specs and the denylist stay in the vault; a
    proposal may say *observed in one vault*, never whose.
  - Found while implementing: the vault override pointed at a path that **no longer existed**,
    so the setting had already been silently broken.
- **`/inbox` routes an `idea` to an `_ideas.md` instead of leaving an orphan.** The
  classifier already recognised `idea`; the target column said *"None (already saved)"*,
  so an idea captured through the skill became an inbox item nothing ever looked at again.
  It now appends **one line, verbatim**, to the nearest `_ideas.md` — the project's if the
  content names one, the organisation's if it has one, otherwise `_inbox/_ideas.md` as the
  default. No inbox item, no frontmatter, no archive cycle.
  - **Never creates an `_ideas.md` that does not exist** — falls back to the inbox default.
    New surfaces are the owner's decision.
  - **Never routes an idea into a task ledger, an issue tracker or a changelog.** These
    files exist precisely because they have *no* automatic input into project work; an idea
    becomes a task only when the owner writes it into `_capture.md` themselves.
  - **Does not ask which file** when the content places itself — a confirmation prompt costs
    more than the filing saves, and the whole value of the surface is that writing is free.
  - No version bump: a routing rule inside an existing classification, no schema or
    interface change.
- **MIT LICENSE.** The repository has been public since it was created, and the README invites
  anyone to clone it and symlink a skill — but with no license file the default was
  all-rights-reserved, which said the opposite. MIT states what the repo already behaves like.
  No version bump: this is repository governance, not a change to any skill, so it does not
  trigger the landing-page/Marvin cascade in `docs/RELEASING.md`.

## [1.72.1] - 2026-09-22

### Added

- **`<venture>/.jirameta/` is declared (contract 24 → 25), with `external_systems.jira`
  beside `chats:` and `repos:` (ops_config schema 1.4).** The vault archived what was
  *said* (`.teamschats/`) and what *shipped* (`.githubmeta/`); what was **tracked** was
  missing, and it is the half that says what is planned rather than what already
  happened. Third archive, same layout, so a reader that walks one walks all three.
  - Metadata only: status, assignee, dates, released versions. An issue's description
    and comment thread are the conversation itself — they stay in the tracker.
  - `status.md` is rewritten on each fetch and the dated files are the record, for the
    reason CR-055 gave: issue state is a *reading* taken at a moment, not an event.
  - Written by a `jira metadata archiver` component. **It holds a credential**, unlike
    its GitHub sibling, which borrows an already-authenticated `gh`. The tracker has no
    equivalent, and that is the one place this pattern is less clean than the one it
    copies — stated rather than discovered during setup.
  - Read-only by construction: every call is a GET, so the archive cannot become a
    participant in the work it records.
  - **A capped fetch declares itself partial.** Found while building it: two real boards
    held more open issues than the limit and reported a round number equal to it.
    Recording 500 of 900 silently reads as a complete board and makes every count drawn
    from it wrong.
  - One schema subtlety worth reading twice: an **absent** `reads` takes the default,
    `reads: []` means read nothing. A falsy check collapses the two, which it did once.
  - CR-074. Implemented in `vault-tools/jira-meta-cli` 0.1.0.

## [1.72.0] - 2026-09-22

### Added

- **CR-072: a folder can declare itself a recurring series.** `/ops projects` answers one question --
  *what is wired* -- and scanned only `_projects` and `_products`. A recurring series does not have to
  live there. On the vault this was found on, the **most** heavily wired loop in the vault -- generated
  agendas, an enforced carry-forward contract, a staged recap, 68 dated notes, its own changelog,
  tasks and insights -- lives in a meetings tree and appeared in the listing not at all. **A command
  that reports what is wired and silently omits the most wired thing is worse than no command**, because
  its output is complete-looking and nothing tells the reader the scan had a scope.
  A top-level `series: {name, cadence}` block opts the folder in. **Declared, never inferred:** treating
  any config-carrying folder with dated notes as a series classifies every org root as one.
  `cadence` is shown, because `escalate_after: 3` is three weeks on a weekly and three months on a
  quarterly -- the same argument CR-057 made when it put `escalate_after_days` beside the session count.

### Fixed

- **An inherited loop read as no loop.** `carry_forward` was resolved from the folder's own config only,
  so a series -- which inherits its loop from an ancestor config -- was classified *configured, no loop*
  while its loop demonstrably ran. The declaration licenses a nearest-wins walk up the chain.
  **The walk is deliberately not extended to project folders.** An org-level `carry_forward` block names
  one series in its `note_suffix`; letting siblings inherit it reported two correctly-classified
  projects as loop wired on the test vault. That is CR-067 in the opposite direction, and it is the
  worse of the two: an under-reported loop is found the moment someone runs the agenda command, an
  over-reported one is found after an item has fallen through an agenda nobody generated.
- **A folder holding dated notes directly read as empty.** Note counts and last-movement looked in
  `<folder>/meetings/` and nowhere else -- correct for a project, which *has* a meetings folder, wrong
  for a series, which *is* one. Both now fall back to the folder itself. **Not suspected, and not
  limited to series:** three project folders moved out of *empty or dormant* on the test vault, holding
  three, one and one dated notes plus a README each. One had been written to four days earlier and was
  reported as having no content at all.

**Contract:** additive, 23 -> 24. `schemas.ops_config` 1.3 -> 1.4. A client on 23 ignores the block.

**Known and deliberately unfixed:** a *project* whose loop is genuinely declared at org level is still
misreported. It cannot be fixed by inheritance, because the org block names its series -- the block
would have to say whether it is generic or series-specific. Separate CR, separate contract change.

## [1.71.3] - 2026-09-22

### Fixed

- **One unreadable archive config no longer takes the whole project brief down.** The brief resolved a
  declared chat by reading every `_chat.json` under the archive directory with no guard. On a
  cloud-backed vault a file synced from another machine is *dataless* until it is pulled, and the read
  raises `OSError` (`EDEADLK`, *"Resource deadlock avoided"*) rather than returning nothing — so the
  first such file aborted the run before any output.
- **The failure was also in the wrong place.** Archive freshness is the least important of the brief's
  six blocks; it was killing the five that matter — loop position, chain integrity, what is carrying,
  what is staged unsent, and when the record last moved. Unreadable configs are now skipped, and the
  chat line reports how many could not be read: a silently shortened list is the same class of defect
  as the crash, only quieter.

**Observed:** 110 archived chat folders on one vault, 74 of them not yet materialised locally after
another machine had refreshed the archive. The brief had worked minutes earlier with 37 folders, all
local — the defect was latent until the archive grew past what one machine had pulled.

## [1.71.2] - 2026-09-22

### Fixed
- **CR-071: the agenda read one of a project's chats.** `external_systems.chats` has always been a
  list, but `from_chat` took a single item from it (`next((x for x in chats if x.get("default")),
  chats[0])`) and dropped the rest without a word. `default:` is a dispatch concept — *where does this
  project post?*, one answer — that had been reused for retrieval, which has no default. Every declared
  chat is now read. Measured on a live project declaring three chats: **12 of 218 messages** were being
  retrieved over a four-week window.
- **A retrieval failure was counted as a message.** `from_chat` returned its own diagnostics in the same
  list as chat traffic, so "declared chat not in the archive" rendered as `1 chat message(s) since …`.
  Problems now print separately and never reach the count.

### Changed
- `from_chat` returns one record per declared chat (`{name, messages, problem}`) instead of a flat list,
  so the caller reports **per chat**. Where more than one chat carried traffic the agenda prints a
  breakdown under the total — an undivided number does not say which chat to go and read.
- The archive is indexed once per run rather than re-globbed and re-parsed per declared chat.

## [1.71.1] - 2026-09-22

### Fixed

- **The generated round table rendered as a collapsed list.** The header row carried two cells against
  a three-cell separator. Header, separator and rows now come from one cell list, so any
  `round_columns` configuration stays consistent.
- **The round table was also empty.** `config()` kept only each person's name and discarded `areas`
  and `role`, so the first configured column was blank although the roster had held the answer since
  the series began. It is now prefilled from the roster; the remaining column stays blank because it
  is filled live.
- **A person-line's carried item was read from the label instead of the remainder**, printing a row
  whose item and owner were the same name and dropping what that person actually owed. `item_of()`
  now distinguishes the two carry-forward shapes.
- **An item with an owner but no note read as UNOWNED.** `carried()` strips a leading `" —-:·"`, which
  removed the very separator `owner_of()` looks for. The error ran in the worst possible direction:
  it converted owned items into the one class the mechanism exists to surface. Owners are also matched
  against `aliases`, so a roster rename no longer quietly empties a row.

### Changed

- **Carried items now route to their owner's row in the round.** The chain already held the
  information; it was printed once at the top and then dropped, so the round asked everyone the same
  empty question. Items with no owner are named under the table, where the absence bites.
- **`adjacent: true` excludes a person from the round table only** — not from name resolution
  elsewhere. A name with a permanently empty row teaches the room to skip rows.
- **The chat archive is retrieved but no longer printed into the agenda.** It is context for whoever
  writes the agenda and the facilitator sheet, not team-facing content: raw message lines are noise,
  and quoting a colleague's own message back at the room reads as surveillance rather than
  preparation. The run reports the count so a silent archive is still distinguishable from a quiet one.
- **Repository movement moves to an appendix and becomes a per-area pivot** rather than a flat list,
  and **opening an issue now counts as movement** and is marked — an issue arrives with
  `updatedAt == createdAt`, so it was already in the list but indistinguishable from one merely
  relabelled. Unassigned counts are totalled, because that is the same shape as an unowned
  carry-forward line in a second place.
- **A second output is written: a plain-text post for a chat client.** Markdown tables flatten into
  unreadable runs when pasted into chat, so the post carries no table at all. The full agenda keeps
  the detail and the post links to it.
- **The recap step must read the declared vault-side standard before writing**, never write from a
  previous recap, and count whatever that standard states as countable. **No counts are stated in the
  skill and none may be added** — how much a recap carries is a property of the session and of the
  venture's contract, not of the tool. A precedent that has already drifted hands the drift on with
  full confidence.
- **Taking anything out of `.ephemeral/` is a move, never a copy, renamed on the way.** A copy leaves
  the original on the 14-day sweep clock while the reference points at the survivor, and the two files
  then disagree about which is real.

## [1.71.0] - 2026-09-22

### Added

- **`classification` gains a third value, `management-only` (CR-070, contract_version 23).** Named
  recipients rather than a group. The first two values scale a group; the third leaves group
  distribution altogether.
- **The permissiveness order is now declared, not inferred:** `team-wide-safe` > `team-only` >
  `management-only`. Warn-on-widening needs the order, and a dispatcher guessing it would be a
  dispatcher deciding policy (CR-047).
- **`Klassificering` added to the `/outbox` manifest schema** with all three values and the test for
  each — a CR-066 loose end. The field had been declared in the contract but never reached the
  document an author reads while staging, which is how a sixth value gets invented next time.

### Changed

- **CR-066 settled the enum at two values by surveying live manifests.** That method establishes what
  the values are *called*; it cannot establish how many there are, because a survey finds only what
  someone already wrote. The next manifest staged needed a value the survey could not have seen, and
  was written with an undeclared one — by an author correctly following a standard that already
  defined three levels. **A schema that cannot express what its source document mandates relocates
  drift rather than preventing it.**

### Fixed

- **`core_skills_version` was 1.69.0 while the changelog was at 1.70.0.** Corrected as part of this
  bump; `README.md` carried the same lag.
- **The README's changelog entry count said 105; the file held 122.** A count nobody recomputes drifts
  silently, which is the same failure class as the undeclared enum value this release fixes.

## [1.70.0] - 2026-09-22

### Added
- **Status/Results Report standard in `ops-base`** (CR-069) — the measurement-driven sibling of the TWO-TIER meeting summary. A status report's input is a data source + a period (not a transcript), and it looks forward: "is this working, and what is the one thing slowing it." Declares six required elements — scorecard-first trend (not a snapshot), partial-period guard, reconciliation invariants, honest provenance + blind spots, a warn-not-fail data-freshness gate, and owner-ranked actions. A producing skill references the standard and supplies its own metrics, reconciliation identities, freshness thresholds and cadences. Business-agnostic; explicitly NOT a `/ops` format (that processes meetings). `contract_version` 21 → 22 (additive — changes no existing format or section order).

## [1.69.0] - 2026-09-22

### Changed

- **BREAKING (contract 20 -> 21): `<venture>/.chats/` is now `<venture>/.teamschats/`.**
  CR-047 declared `.chats/` when there was one kind of chat. There are now two, and
  the other -- Claude Code's own session transcripts -- is the one a person is more
  likely to go looking for. A vault folder called `.chats/` does not say which it
  holds, and the wrong guess fails silently: you open it, find Graph message JSON,
  and conclude the archive is broken.
  - The folder was never generic. Only `teamschatcli fetch` writes it. The name
    claimed a breadth the content never had.
  - It now matches `.githubmeta/`, declared by CR-055 as its deliberate sibling:
    same layout, source named in the folder.
  - **`external_systems.chats` is NOT renamed.** That is a config key naming a class
    of system, and a venture may declare chats from a provider that is not Teams. The
    key stays generic because the concept is; the path is specific because its writer
    is. Renaming both would be a misreading.
  - Breaking, and not staged behind a transition period. Every reader could be
    enumerated -- two `/ops` scripts, one `DATA_DIR`, five documents -- and all moved
    in the same pass before anything wrote to the old path again. A compatibility
    window for clients you can count is ceremony.
  - The live archive (36 chats, 169 files) was backed up to
    `~/Projects/_archive/260922-chats-before-rename.tar.gz` before the move, and
    `teamschatcli` was re-run afterwards to prove it resolves the new path.
  - **Entries below keep the old path.** They record what the folder was called when
    they were written. A changelog rewritten to match the present is not evidence.
  - CR-068.

## [1.68.1] - 2026-09-22

### Fixed

- **The two halves of the contract could disagree about who writes what, and nothing
  noticed.** `<folder>/_ops.yaml` has permitted a dispatching surface to add one
  `external_systems.chats` entry since CR-064 — but the `dashboard` component's
  `writes` never said so. `check-components.py` validated a component's writes
  *against* the declared paths and not the reverse, so a path naming a component as a
  writer that the component did not claim passed silently for a day.
  - Checked in both directions now. Verified by removing the claim and watching it
    fail.
  - The match is whole-word and skips skills: `/daily-dashboard` contains "dashboard"
    and is a skill, not that component — a substring match read it as a missing claim.

## [1.68.0] - 2026-09-22

### Added

- **`classification` declared in the manifest (CR-066, contract_version 20).** Who may RECEIVE an item,
  as distinct from `channel`/`contact` which say where it is going. Two values: `team-wide-safe`
  (the default when absent) and `team-only`.
- **Declared after the fact, like the status-note.** 20 live manifests already carried the field before
  any schema mentioned it — and had grown an undeclared synonym, `internal`, used once. That drift at
  n=20, unnoticed, is the argument for declaring it.
- **Authored by the skill, read-only to a dispatcher.** A dispatching surface may write `channel` and
  `contact`, so without this an operator can widen the audience of an item never written for it and
  nothing in the file objects.
- **Decided: warn on widening, do not refuse.** A warning reads a field the skill authored and asks for
  confirmation; refusing would be the dispatcher deciding what a classification *means*, which CR-047
  declares is not its to decide. Passive display was rejected too: 19 of 20 manifests sit at the most
  permissive value, so a field shown and never acted on would read as decoration.
- The warning itself belongs to the dispatching surface, outside this repo.

## [1.67.0] - 2026-09-22

### Fixed

- **A disabled config block is truthy, and two readers treated "off" as "on" (CR-067).**
  `list_projects.py` tested `if pp.get("carry_forward")` and `build_agenda.py` tested `if not cf`.
  A block written to DISABLE the feature is a non-empty dict, so both read it as enabled. This is
  not cosmetic: the config chain makes `enabled: false` the only way a project can decline a
  carry_forward an org layer turned on above it, so **the one correct way to say no was the way
  that said yes**.
- **`build_agenda.py` also fell through.** Skipping a disabled block and continuing the upward walk
  let a further-away `enabled: true` override a nearer `enabled: false` — the opt-out failing in the
  single direction it exists for. A disabled declaration now stops resolution, matching the
  function's own contract that the nearest declaration wins. It exits with a message rather than
  building an agenda against an inherited note suffix.
- **Three states, not two.** No block means no loop; a block without `enabled` means one written
  before the flag existed and stays wired; only explicit `false` disables. Normalising a missing
  block to `{}` makes the default fire and reports every configured-but-loopless project as wired —
  caught in verification, not in review.

## [1.66.0] - 2026-09-21

### Added

- **`/ops projects` — which folders are pipelines, and which are just material (CR-065).** A folder
  under a projects tree may be a running loop or a pile of transcripts, and from the outside they are
  indistinguishable: same depth, same naming, several with a CHANGELOG and a `meetings/` folder.
  Measured on one vault: **39 project-shaped folders, 4 carrying a config, 3 with the loop wired.**

  The cost of guessing runs both ways. A session opening a folder with `meetings/` and a CHANGELOG
  reasonably assumes the loop applies, runs `/ops brief`, and gets a report shaped by defaults that
  folder never declared — **not wrong so much as meaningless, with nothing in it saying so.** The
  opposite error is worse: hand-writing an agenda beside a generator that would have produced one.

  Grouped by how far each is wired. **"Material only" is not a defect** and the output says so — a
  discussion topic that runs nowhere is a legitimate thing for a vault to hold, and without that line
  the list reads as a backlog of unfinished setup. Last movement comes from the changelog where there
  is one, because a changelog entry is a deliberate act and an mtime is whatever a sync did last.

  **It does not replace a hand-written project registry**, which carries intent and is authoritative for
  it. *What am I driving* and *what is wired* are different questions. Pairs with `/ops brief`: wide and
  shallow against one project deep.

## [1.65.0] - 2026-09-21

### Added

- **`avskriven` — resolved without being sent (CR-047, implemented).** Some items are
  resolved by a decision *not* to send them: a recap the meeting made unnecessary,
  questions that will be asked in conversation instead. `archive` required a sent
  status, so those could never be filed — they accumulated in `_outbox/` looking
  unfinished while actually being done.
  - Archivable on the same terms as `skickad`, **with one addition: `## Utfall` must say
    why.** "Not sent, because X" is an outcome; an item filed without one is
    indistinguishable later from one somebody abandoned.
  - `list` shows them under **RESOLVED, NOT SENT** rather than among the pending,
    because a pending list containing resolved items is a list nobody trusts.
  - A dispatching surface may set the status, for the same reason it may set
    `skickad`: whether something was sent is an observation. It must not write
    `## Utfall` — what the outcome *means* is this skill's judgement.

## [1.64.0] - 2026-09-21

### Added

- **The README's loop diagram is generated from `working_loop`, and staleness fails the check.**
  `scripts/render-loop.py` renders the Mermaid graph from the declaration; `--write` replaces the block
  between markers, `--check` fails when the committed block no longer matches, and
  `check-components.py` runs that check so drift is caught without anyone remembering to look.

  **The hand-drawn diagram was already two steps behind within hours of being written** — missing
  `orient` and `deliver`, both added the same day. CR-062 declared the loop so the README and the
  landing page would stop being two hand-written copies; a hand-drawn picture beside the declaration was
  simply the third. Both now render one source.

### Fixed

- **Two steps declared they produced the same artifact, which hid the edge that closes the loop.**
  `carry` and `agenda` both listed *the agenda* as output, so the renderer attributed it to the first
  and `carry` appeared to produce nothing anyone used. `carry` now produces **the note's carry-forward
  section** and `agenda` consumes it — which is what actually happens.

  Found by drawing the graph from the declaration. **A duplicate producer is invisible in prose and
  obvious in a diagram**, which is most of the argument for generating the picture rather than drawing
  it.

## [1.63.0] - 2026-09-21

### Changed

- **A dispatching surface may record one chat in a folder's ops config (CR-064).**
  `<folder>/_ops.yaml` was declared `user (manual)` only. It still is, in every respect
  but one: a dispatcher may add a single `external_systems.chats` entry, and only after
  showing the exact lines and being confirmed.
  - **Why this one fact.** It is the only thing a dispatcher knows first-hand that a
    person cannot easily get right: two chats in the live vault share a name exactly,
    so picking from a listing of seventy is a coin flip that nothing records. The next
    session guesses again.
  - **Never on send.** The block stays hand-written precisely so a tool cannot turn an
    accident into a declaration; an offer made after a successful send would be exactly
    that. The offer appears only when a project has no chat declared at all.
  - It refuses rather than guesses: an unknown project, a duplicate, a file whose shape
    it does not understand, or unparseable YAML all leave the file untouched. A second
    chat is never made the default — changing which chat is default is a decision, not
    an addition.

## [1.62.0] - 2026-09-21

### Fixed

- **`/ops brief` is declared where it is actually used — picking a project up — not under the weekly
  checks.** CR-061 built it for orientation *before work resumes*; the loop filed it inside the weekly
  `check` step alongside lint and sweep. Those are different jobs at different times, and someone
  reading the declaration would have run it once a week instead of every time they opened a project
  cold — the one moment it exists for.

  New first step `orient`, in its own phase, *when picking it up*. It is the only step that answers
  **"where did this leave off"**, and the loop had no phase for that at all: it began at set-up and
  assumed whoever ran it already knew the state.

  Removed from the `check` command at the same time. **One command declared in two steps is the drift
  CR-062 exists to prevent** — the two copies diverge and the reader cannot tell which is current.

## [1.61.0] - 2026-09-21

### Added

- **The loop declares both of its ends.** Rendering it for the first time showed it stopping short at
  each — obvious in the output, invisible in the declaration.

  **Input.** A transcript was produced only by `meet`, as though the meeting were the sole route in. It
  is not: a recorder into a knowledge base read over MCP, a file dropped in, or text pasted straight into
  the session. **The loop does not care which** — it cares that the source is *named in the note*,
  because two recordings of one meeting is the normal case and a note that cannot say which one it came
  from cannot be corrected against it.

  **Output.** The loop ended at `_outbox/<item>/_manifest.md` — a file, not a person. New `deliver` step
  (external): a dashboard reads `_outbox/`, previews the staged item and delivers it over the channel its
  manifest declares — a chat workspace through the messaging client, or an email draft a person presses
  send on. It writes back `status`, `status-note`, `channel` and `contact` **only**, per the dispatch
  contract; it never authors a manifest, decides what a status means, or archives.

  `record` now consumes *the message, delivered* rather than the manifest, so the chain ends where the
  material reaches someone. Thirteen steps; `check-components.py` passes.

## [1.60.0] - 2026-09-21

### Added

- **A loop step names its command, and `/ops help` renders the declaration (CR-063).** CR-062 declared
  the loop so the README and landing page could render one source. It stopped one step short of the
  question a person actually asks: *which command do I run.* A step said *"the agenda generator"* and not
  how to invoke it, so `/ops help` — whose own spec commits it to describing the flow — was about to
  become the **fourth** hand-written copy of the same twelve steps. **The cost of a stale copy is highest
  there**, because a help command is read by the people who cannot tell that it is wrong.

  Optional `command:` on the nine steps that have one. `/ops help` now renders by phase in declared
  order, each step showing its command and its **`consumes` → `produces`** — the question after *which
  command* is always *what does it need and what do I get*, and the declaration already held both.

  **Manual steps show `why_manual` where the command would be.** That substitution is the most useful
  line in the output: it tells the reader nothing is missing.

### Changed

- **`check-components.py` holds the two claims against each other.** A step cannot be both `manual` and
  commanded — if it can be run it is not manual, and a reader resolves that contradiction by guessing.
  And a step with no `command`, no `manual` and no `external` now fails: silence reads as an unfinished
  feature, which is the failure `why_manual` exists to prevent, one field over. Both verified against a
  deliberately broken declaration.

## [1.59.0] - 2026-09-21

### Added

- **`working_loop` — the steps a person takes, declared (CR-062).** Twelve steps in
  order, grouped by phase, each naming what it consumes and produces. The three manual
  ones are marked and each says **why** it is manual, because a step marked manual and
  not explained reads as an unbuilt feature.
  - **Declared rather than drawn twice.** The README and the landing page both render
    a diagram of this loop. Two hand-written copies are two things to keep true — which
    is exactly how the README's release list went seventeen versions stale.
  - `check-components.py` now validates it: a step cannot name a vault path nothing
    declares, cannot consume what no step produces, and cannot be marked manual
    without a reason. Two entries failed on the first run and were fixed.

## [1.58.0] - 2026-09-21

### Fixed

- **The gap-explainer rendered on every agenda that had any item older than a day.** The carried-item
  tuple grew from four fields to five in v1.53.0 and one unpacking was left as `*_, g`, which from then
  on read the **age** where it meant the **gap count**. So a footnote explaining what `skipped` means
  appeared under tables where no item was skipped. A wrong explanation is worse than none: it teaches the
  reader a column that is not there.

- **A round table with no roster and no extra columns rendered malformed and empty** — a header with one
  cell, a separator with two, and a blank row. A table is only worth its space when it has rows; with no
  roster the section now carries the prompt alone.

### Changed

- **Carried items are split into what is owed *into* this session and what is still carrying.** Sixteen
  undifferentiated rows is a wall, and the five raised at the last session — the actionable ones — sorted
  to the bottom because the sort ranks by session count. The split puts them first and labels both
  groups; below two items the table stays single.

## [1.57.0] - 2026-09-21

### Fixed

- **`/ops brief` finds a series' staged items where the series is not a folder (CR-061 follow-up).** The
  outbox match compared a manifest's project field against the folder the config was found in — which,
  for an org-level series, is the **venture**, not the series. The block simply never appeared, and an
  empty block is indistinguishable from nothing staged. New optional `carry_forward.project` names the
  series as a manifest writes it. On the first run with it set, one series showed **two recaps blocked,
  one of them for 27 days.**

- **An item staged ahead of its session no longer reports a negative age.** Staging an agenda before the
  meeting is the normal case; `-1d` reads as a bug rather than as *not yet due*. Future dates render as
  `in 1d`.

## [1.56.0] - 2026-09-21

### Added

- **`note_suffix` may be a list, and takes a wildcard per entry.** A series can legitimately carry more
  than one filename shape — a weekly plus its extra sessions, or a series renamed mid-history. Matching
  only the main shape silently drops the rest, and **an extra session is where the most urgent items tend
  to live**: one twelve-minute extra had six actions, three of them due into the next session, and none
  was visible to the chain.

### Changed

- **The carry-forward section is cumulative, and that is now stated.** It lists everything still open at
  the end of a session, not only what that session produced. The name means what it says — an item
  carries until it closes.

  It matters because the next agenda reads **the newest note only**. Widening the pattern to include
  extra sessions made a short extra the newest note, so a section listing only its own two items would
  have **silently dropped everything still open from the week before**. Writing the section is a review
  of the standing list, not a summary of the last hour.

  **This is the one place the loop's rules pull in opposite directions**, and conflating them breaks
  something either way: the recap is bounded to its own session because it reports what *happened*; the
  carry-forward section is cumulative because it reports what *remains*. A cumulative recap invents
  history; a bounded carry-forward loses items.

## [1.55.0] - 2026-09-21

### Added

- **`/ops brief` — where a recurring project stands, before work resumes (CR-061).** A session opening a
  project cold had no way to ask. `/ops status` reports which *config* applies; `/ops sweep` audits a
  whole vault; `/bod` does exactly this job but for a **software** project — app log, running version,
  health check — none of which a coordination project has. So orientation meant opening the changelog,
  the newest note and the open questions and inferring the rest: four files, performed identically every
  session, with whatever nobody wrote down simply lost.

  Six read-only blocks: loop position (including **whether the next agenda exists yet** — the common
  failure is not a missing note but a missing agenda), chain integrity, what is carrying with sessions
  and age and how many are `UNOWNED`, archive freshness, **staged-and-unsent**, and the changelog's last
  entry. It writes nothing, fetches nothing and judges nothing.

  Everything it reads was already machine-readable. **The gap was that nothing read it together** — the
  same session that wrote this had earlier worked an hour from a stale checkout because no step asked,
  and found a recap written on a Friday and never sent because a file in a meetings folder carries no
  status.

### Fixed

- **A series whose config lives further up now labels itself correctly.** An org-level meetings folder
  resolves its config from a venture `_ops.yaml`, so the folder name was the venture, not the series.
  The declared `title` is used where there is one.

## [1.54.0] - 2026-09-21

### Fixed

- **Carry-forward config is resolved by the normal chain, and `note_suffix` takes a wildcard.** Both
  found while enabling the mechanism on two series that are not projects.

  **A recurring series is not always a project.** The lookup checked only a project's
  `.claude/ops-config.yaml`, so an org-level meetings folder — which has no project config, only an
  `_ops.yaml` further up — found nothing and fell back to defaults **silently**. It now walks both,
  nearest first.

  **Real filenames are not uniform.** One series carries a week number (`coreteam-weekly-w38`), another
  carries participants who change (`bi-weekly-Ann-Bo-Cai[-Dee]`). An exact `note_suffix` finds
  neither, so it now takes a `*` wildcard.

  **And a wildcard alone is not enough.** It matches greedily: `coreteam-weekly-w*` swallowed that
  series' `-appendix` file and `bi-weekly-*` swallowed its `-preparation`. Companion artifacts are now
  excluded by name — agendas, preparations, priorities, facilitator sheets, appendices, recaps, staged
  messages. **Treating a preparation as a note would read next week's intentions as last week's
  record**, which is worse than finding nothing.

## [1.53.0] - 2026-09-21

### Added

- **Carry-forward escalates on sessions *or* elapsed days, whichever trips first.** `escalate_after_days`
  under `carry_forward`, default 14.

  **A session is not a unit of time.** Three sessions is three days on a daily standup and up to three
  months on a fortnightly one — so a session count alone escalates far too late on an irregular series,
  which is precisely where items go missing. Measured across four real series before adding this, and
  **none of them was regular**: nominally-weekly meetings showed gaps of 7, 14, 21 and 26 days, and a
  fortnightly series had a 59-day gap in its record. On that series an item could carry for two months
  and still read as `2` — below threshold and invisible, which is the exact failure the escalation
  exists to catch, reintroduced by measuring in the wrong unit.

  The days rule is effectively inert on a daily series, where sessions trip first. It exists for
  everything else. Age is shown in the table from seven days, so the count and its meaning are visible
  together rather than one standing in for the other.

## [1.52.0] - 2026-09-21

### Fixed

- **The agenda generator honours a declared schedule instead of assuming daily.** Not every standup is
  daily. A twice-weekly Monday/Thursday series generating a Tuesday agenda produces a file nobody opens
  — and worse, the carry-forward chain then looks broken on Thursday, because the Tuesday file is the
  newest thing in the folder with no note behind it. A cadence mismatch would have manufactured the
  exact failure the chain check was added to detect.

  The next session is read from `carry_forward.schedule_days`, falling back to any
  `meeting_types.*.schedule.days` already declared, and finally to the next weekday. Found when enabling
  the mechanism on a second series whose cadence had changed from daily five days earlier — the config
  said so, nothing had read it.

## [1.51.0] - 2026-09-21

### Fixed

- **A reappearing carry-forward item keeps its count (CR-057 follow-up).** The session counter counted
  *consecutive* appearances and broke on the first absence, so an item carried on the 16th, dropped from
  the 19th and carried again on the 21st read as brand new and its escalation clock restarted. **A
  genuinely stuck item could hide indefinitely by skipping every third session** — which is the exact
  outcome the escalation exists to prevent.

  It now counts appearances. Two rules make that safe: a note with **no carry-forward section is
  skipped rather than counted as an absence** — that note says nothing about any item, and reading its
  silence as *resolved* is the same mistake in a different place — and an item missing for more than two
  sessions is treated as a fresh raise, because *carried in March, back in September* is a new problem
  wearing an old name.

  **Gaps are reported rather than hidden** (`3 · skipped 1`). A gap has two readings that are identical
  from here — a note that dropped the item by mistake, or one resolved and later re-raised — so the
  count stands and the ambiguity is shown to the person who can resolve it.

  Measured on a real series: two items that both read as **1** under the old logic are **4** and
  **3 · skipped 1**, and both now trip the escalation.

## [1.50.0] - 2026-09-21

### Added

- **The post-meeting recap, generated on request (CR-059).** Step 9's third audience: the summary is the
  archive, the priorities artifact is for the people doing the work, the recap is for people who need to
  know and were not there. `recap_artifact` under `workflows.post_processing`, default off.

  **Shipped with one amendment to the proposal: it is offered, not produced.** Every other Step 9
  artifact runs as a side effect of the pass. The recap does not, because it is the only one that
  **leaves the building** — it reaches people who were not in the room and who read it once. The
  proposal's own §5 bounds its content to a single transcript; what follows, and the proposal does not
  say, is that the transcript is **the narrowest of the three inputs a project has**. The chat and repo
  archives hold decisions the room never said aloud. So an automatic recap is not merely incomplete but
  **confidently incomplete, and invisibly so to its readers**, who have no transcript to check it
  against.

  The content gate still applies after the request: a recap is warranted only where the meeting produced
  a schedule, ownership or scope change, a release or moved date, a reframing finding, or an ask of the
  wider team. Otherwise say so and stop — a recap that restates the working list trains people to stop
  reading recaps.

  **The source boundary is the hardest constraint and is spelled out**, because two other rules read as
  licence to break it: *the first block carries what most changes the reader's world* governs ordering
  within a session, not eligibility; *reframe, do not just report* means saying what was said more
  clearly, not adding what was not said. An unsent recap has **expired, not accumulated** — it goes out
  late carrying its own date, never folded into the next one.

  Staged as a folder with a manifest, never a loose file. The generator **authors the manifest and never
  writes `status` or `status-note`** — those record what a dispatching surface did first-hand, and the
  send is a human act. It defines no channel or recipient vocabulary of its own; `channel:` selects
  which value to write into the existing field.

### Fixed

- **`carry_forward` and `recap_artifact` are now schema-known in `ops-config/base.yaml`.** `carry_forward`
  shipped in v1.49.0 without being declared there — the same defect CR-059 was written to name: a
  documented key that no default declares looks solved while `/ops status` cannot report it.

## [1.49.0] - 2026-09-21

### Added

- **The agenda is generated from what did not land (CR-057).** A series wrote an agenda, held the
  meeting, recorded a note — and nothing compared them. Measured on one project: of seventeen agenda
  items, six fell through, and the correlation was not with position on the page. Two items led the
  agenda on two consecutive sessions and were skipped both times. **Every item that fell had no named
  owner present.** `carry_forward` under `workflows.post_processing`, plus `skills/ops/build_agenda.py`,
  which reads the newest note's `## Carried forward` section and writes the next agenda with those items
  above the round, each showing how many **consecutive** sessions it has carried. At the threshold the
  agenda says so itself: an item surviving three agendas has no owner who is present, or is not actually
  being asked for. Owner is read from a defined position, never guessed from prose — anything else is
  `UNOWNED`, and that is the finding rather than a parse failure.

- **Retrieval before the agenda, from the declared archives (CR-058).** A transcript carries only what
  was said out loud. On 2026-09-21 a test matrix agreed in the series chat at 07:23 appears in **no
  transcript**, reaching neither the note nor the recap; the same morning two dozen issues had changed
  state, almost none assigned. `build_agenda.py` writes a *Since the last standup — not said in the
  room* block from `external_systems` (CR-054) — **the first skill-side consumer of that declaration**,
  and the first reader of both archives it points at. `chats:` is a **retrieval source**, not only a
  send destination. Both sources are **read from their archives** — `.chats/` (CR-047) and
  `.githubmeta/` (CR-055) — so an agenda generates with no credential and no connectivity; the chat
  folder resolves by **platform id** rather than a second hand-written name; `reads:` is honoured where
  the archiver recorded it; and a snapshot older than the last note says so rather than passing stale
  rows off as news. Adds no configuration.

### Changed

- **The recap is requested, not produced automatically (CR-058).** Proposed as an amendment to the
  recap-artifact CR. The recap is the one artifact that leaves the building; assembled automatically
  from the narrowest of three inputs it is confidently incomplete, and invisibly so to readers with no
  transcript to check it against.

## [1.48.0] - 2026-09-21

### Changed

- **Staged folders name the subject, not the artifact inside them (CR-056).** `/outbox` documented
  `YYMMDD-<contact-or-project>_<context>/` and never said what `<context>` means. Left undefined, four
  staged items in one vault interpreted it four ways in five days, and one named its folder after a file
  it later no longer contained. The right side names the **subject of the send**; a staged item is a
  folder whose `_manifest.md` already enumerates its contents. The exception is where the artifact type
  *is* the subject — a deck sent as a deck, a pre-read as a pre-read. The left side names the
  **recipient**, not the project: the project is recoverable from the content and the manifest, while
  who it goes to is the one thing a folder listing cannot otherwise tell you.

## [1.47.0] - 2026-09-21

### Added

- **`<venture>/.githubmeta/` is declared, with the component that writes it (CR-055).**
  A repository metadata archive: issues with their state and dates, releases, commit
  subjects, a docs listing. **Metadata only — never the code**, because a vault holds
  the record of work rather than the work.
  - The sibling of `<venture>/.chats/`, and deliberately the same shape: a folder per
    subject, a manifest saying what the folder is, dated raw data, a dated `.md` for
    reading. Two archives answering the same kind of question should not need two
    mental models.
  - **One difference, stated rather than discovered:** a day's file is a *snapshot*,
    not a merge. Chat messages are events and accumulate; issue state is a reading
    taken at a moment, so the later fetch of a day is the truth rather than twice the
    data.
  - This is what makes CR-054's `repos:` block readable by something other than a
    dashboard — the gap that CR-054 itself named: *a documented config key that no
    tool reads is the same failure as an undocumented habit.*

## [1.46.0] - 2026-09-21

### Added

- **`external_systems` in the ops config (CR-054).** A folder declares the systems its
  work actually lives in: the chats it posts to, and the repositories it concerns.
  Resolved by the existing config chain, so an org declares once and a project
  overrides.
  - **Why:** a recap staged in `_outbox/` has to reach a specific chat, and nothing said
    which. The chat was picked from a live list of seventy by recognising the name —
    which works until it does not, and leaves no record of where a project posts.
  - **A declaration, not a credential.** No tokens. It says *which* chat and *which*
    repository; how a tool authenticates stays in that tool's own config. That
    separation is what lets the block live in a vault file at all.
  - **Hand-written.** A tool may read it and offer what it finds; it must never append a
    chat it happened to send to, because that turns an accident into a declaration.
  - `reads:` under a repository is a scope — `docs`, `issues`, `releases`, `pulls`. The
    intent is metadata, never cloning a codebase into the vault.
  - A missing block is not a defect. A tool falls back to what it did before.

## [1.45.0] - 2026-09-21

### Changed

- **The manifest's fields are named by identifier, not by label (CR-053).** Five entries
  described them as "Status, Kanal, Kontakt" — the Swedish labels a vault writes them
  under. In a public contract that reads as Swedish identifiers, and it invites exactly
  the mistake `identifier_language` was written to prevent: a tool hardcoding the label.
  They are now `status`, `channel`, `contact` and `canonical source`, with one entry
  stating that the written form follows the vault language and belongs in a
  vocabulary file.
  - The `identifier_language` rule now says this applies to the contract itself.

### Added

- **The status-note field is declared, and a dispatcher may write it.** It was in use by
  **104 of the live vault's manifests** while appearing in no schema — it grew in
  practice. `Status` is parsed by a pattern; the note is read by people and carries what
  actually happened: the channel, the time, a published URL, why a send was partial.
  - The dispatcher's permitted writes go from three fields to four. The boundary the
    `never` clause draws is unchanged and now stated explicitly: **it may record what it
    DID first-hand, because that is observation; it may not write what the outcome MEANS
    for the item.** The outcome section and the reply checklist stay the skill's, which
    is what makes archiving the skill's too.

## [1.44.0] - 2026-09-21

### Added

- **The inventory scanner is a component, and `_INDEX-*.md` is a declared path (CR-052).**
  A local script sweeps the machines a vault describes and regenerates the registers
  saying what runs where. It writes vault files and was not in the graph.
  - It is the one component that **bridges the two maps**: its input is
    infrastructure and its output is a vault file. That is why declaring it also
    settles where the boundary runs.
  - The registers are GENERATED in the `write_ownership` sense — a hand edit is lost
    on the next sweep.

### Fixed

- **`check-components.py` let a prose write pass unchecked.** An entry phrased as
  "the generated registers at vault root" named a file without looking like a path,
  so nothing verified it — which is how the scanner's write passed on the first
  attempt while declaring nothing. Prose is still allowed, but any vault-file shape
  inside it is now checked.

## [1.43.0] - 2026-09-21

### Added

- **`_infrastructure/` and `_architecture/` declared (CR-051).** Two vault-root
  surfaces that answer the same question one layer apart: `_infrastructure/` documents
  the machines — topology, connectivity, who operates what from where — and
  `_architecture/` documents the software system: which components exist, which
  repository holds each, what reads and writes the vault.
  - `_infrastructure/` has been named in `prefix_conventions` since CR-034 but was
    never declared as a path, so nothing said who writes it or what it holds.
  - Both are SINGLETON by the CR-036 test: each describes the system as a whole, so a
    folder-scoped copy would describe nothing.
  - The split matters for what each may contain. `components:` in this file is the
    source and is deliberately generic — "a dashboard", "a messaging client" — because
    this file is public. `_architecture/` is where those roles map onto actual
    repositories, hosts and employers, which is exactly what this contract must not
    carry.

## [1.42.0] - 2026-09-21

### Added

- **`components:` — how the parts connect (CR-050).** `vault_conventions` declares how
  each part touches *files*. This declares how the parts touch *each other*: what
  imports what, what calls a third-party service, and which direction each dependency
  runs. Six components, as roles rather than product names, so an installation maps its
  own tools onto them.
  - **Writing it found two undeclared vault files.** `_inbox/_inbox.yaml` — a real
    register with a v2 schema, written by two skills and a dashboard — was in no
    declaration at all, and `_outbox/<item>/_manifest.md` was covered only by its
    parent folder although two different parties write it. Both are declared now.
  - `scripts/check-components.py` verifies every path a component claims against
    `vault_conventions`, checks `depends_on` for cycles, and requires the fields a
    reader relies on. It runs from the alignment check, so the two blocks cannot drift
    apart silently — which is exactly how those two paths stayed undeclared.
  - The rule the graph encodes: **two components that only share a vault file are not
    dependent on each other.** The file is the contract between them. That is why a
    dashboard and a task pipeline can both write the task ledger without knowing the
    other exists.

## [1.41.0] - 2026-09-21

### Added

- **`identifier_language` rule (CR-049).** Identifiers are English; the words a person
  reads are data. Schema fields, enum values, status keys, config keys, dictionary keys
  and variable names are what a second tool must agree with to interoperate, so they
  carry one language. Display text stays in the vault's working language and lives in a
  settings or vocabulary file.
  - The existing `system_file_language` rule covered file *names* only. This covers
    what is inside them, which is where the drift actually was: a dispatcher hardcoding
    the vault's Swedish status words, and a sync tool using Swedish display strings as
    dictionary keys in 38 places.
  - Where the two were historically the same string, the **label** keeps the existing
    spelling. Renaming a key costs nothing; renaming a label changes what an external
    system or a person sees.

## [1.40.0] - 2026-09-21

### Added

- **The task status enum is declared (CR-048).** `schemas.tasks: 2` named a version
  but nothing said which statuses were legal, so three other dialects grew in the gap:
  `open`/`done` written by an external task pipeline, `todo`/`waiting` in operational
  files, and one-off words like `superseded`, `paused` and `obsolete`. The schema in
  the tasks skill has always said `pending | in_progress | blocked | completed |
  cancelled`; declaring it in `ecosystem.yaml` is what makes it checkable by a tool
  that never opens the skill.
  - Split into `active` and `finished` rather than one flat list, because every
    consumer asks one of those two questions rather than testing a specific word.
  - Carries the rule that made the drift harmful in practice: **a reader should
    tolerate an unknown status rather than treat it as active.** A dashboard counting
    only `completed` as finished showed finished tasks as outstanding and put some on
    its overdue list.

## [1.39.0] - 2026-09-21

### Added

- **`outbound_dispatch` declares how staged material actually leaves the vault (CR-047).**
  `_outbox/` has always been where outgoing work is staged, but nothing in the contract said
  what delivers it. External tools now read and write vault paths without appearing anywhere a
  client could discover them. The block names the dispatching tools, the channels they use, and
  what each is permitted to write -- one field of one file, in the dispatcher's case.
- **`<venture>/.chats/` is declared.** A chat archive written by an external CLI: raw provider
  message objects plus a rendered `.md` per day. A dot-folder so the vault's own tooling ignores
  the raw data. Its placement is PER_BOUNDARY -- it belongs to the venture whose account the
  chats came from, never to `_private/`, because the axis is whose material it is rather than
  how sensitive it is.

### Changed

- **`_outbox/` declaration brought up to date.** It described PDFs awaiting send and named
  `mail.app` as a reader. It now states the real contract: one folder per send event, each with
  a `_manifest.md` carrying Status, Kanal, Kontakt and Kanonisk källa, which is what any
  dispatcher reads.
- **contract_version 9.** Additive; clients on 8 ignore the new block.

### Known gaps

- **An item decided against can never be archived.** `/outbox archive` requires a sent status,
  so anything marked superseded, replaced or withdrawn stays in `_outbox` indefinitely -- it was
  resolved, just not by being sent. Recorded in `outbound_dispatch.known_gaps` with a proposal:
  treat a stop-marked manifest as archivable when `## Utfall` states why, since Utfall is
  already the outcome field and "not sent, because X" is an outcome. Owner is the `/outbox`
  skill -- a dispatcher inventing a status the skill does not recognise would be worse than the
  gap.

## [1.38.1] - 2026-09-20

### Fixed

- **The landing-page check stops reporting a version it was never going to find.** The page's
  what's-new title carries the `{v}` placeholder, substituted at render time with the version it
  fetches from the published contract. The check greps the title for a literal `vN.N.N`, found
  none, and reported `[DRIFT] vunknown` on every run -- including runs where the live page was
  correctly showing the current version. A placeholder cannot drift, so it is now reported as
  aligned, with the reason stated.
- **Why it matters beyond the noise:** `/ops sweep` check 8 reads these verdict lines, so the
  false alarm reached the weekly sweep, where it competed for attention with real findings. This
  is CR-041's argument applied to the check itself -- reporting a healthy component as broken
  every week is worse than not checking it.

## [1.38.0] - 2026-09-20

### Added

- **`metric` is a canonical insight type (CR-046).** A measurement where *the number is the claim*
  had no slot in the taxonomy and landed in `learning`, which had grown to 36% of one corpus
  (944 of 2 570 entries) and stopped working as a retrieval filter. The gap was already visible in
  the code: `/transcript`'s Structured Extraction emits a `metrics:` block with `name`/`value`/
  `context`/`trend` and nothing downstream could store it.
- **Five optional fields on a `metric` entry** -- `value`, `unit`, `baseline`, `period`, `trend` --
  so the figure stays machine-readable instead of being trapped in prose. All optional; an entry
  with only `summary` is valid.
- **A write-time test that needs no judgement:** remove the number from the summary. Nothing left
  means `metric`; a claim that still stands means `learning` citing evidence.

### Changed

- `contract_version` 7 → **8**. Additive: clients on 7 ignore the new enum member.
- `metric` is **excluded from CR-013 promotion**, alongside `opportunity`, `quote` and the evolution
  types. The same measurement recurring three times is a time series, not a standing instruction;
  trend questions belong in `/analytics`, which reads source systems rather than the insight corpus.
- `workflows.knowledge_extraction.types` in `base.yaml` gained `metric` -- and `quote`, which had
  been missing since it became canonical in v1.21.0. Nothing enforced the list, so quote extraction
  worked anyway; the omission would have bitten the first reader that trusted it.

### Deferred

- `constraint` (the other half of CR-046) is **not** implemented. A parameter that bounds a decision
  not yet made is a real shape, but the evidence is two independent uses six months apart against
  119 candidate measurements. Named in the CR, revisit after another quarter of corpus growth.
- `reference` -- provenance notes ("where did this go, which copy is authoritative") -- remains
  without a home. Recorded in the CR so the next reviewer does not rediscover it.

## [1.37.4] - 2026-09-16

### Changed
- **`Kanonisk källa` is now REQUIRED in outbox manifests (CR-032).** Every manifest must
  state where its material actually lives: either a path (the attachment is a rendering and
  the outbox copy is disposable) or `ingen (originalet bor här)` (the material exists nowhere
  else, so the folder must be archived rather than deleted).

  **Why:** an audit found 86 outbox items where only 3 of 71 manifests named a source. That
  made a routine question — *"is this a copy or the original?"* — unanswerable without opening
  every folder. PDFs turned out to be renderings, but the mail texts and manifests existed only
  in `_outbox/`, so a bulk clean-up would have destroyed material. The field moves that
  determination to **creation time**, where the author knows the answer, instead of to
  clean-up time, where nobody does.

- **`/ops sweep` check 4 now flags manifests missing the field**, alongside the existing
  sent-but-unarchived and aging findings.

- **`archive` warns but does not abort** on a missing field — refusing would strand legacy
  folders.

## [1.37.3] - 2026-09-12

### Added

- **`check-ecosystem-alignment.sh` verifies `contract_version` against its own comment block
  (CR-045).** The highest `# contract_version N` documented in the file must equal the
  `contract_version:` value below it. Closes the gap CR-044 named: the field drifted for five days
  and four releases because nothing read it back. Placed first among the checks — it is about the
  contract itself, not a component's reference to it.
- Distinct verdicts for the degenerate cases (no comment lines to check against; unparseable field).

### Why it is cheap

Every bump was already written in a fixed shape, which made the comments a checkable declaration
rather than prose. No new config, no new file, and `/ops sweep` check 8 already parses this script's
`[OK]`/`[DRIFT]` lines — so the check reaches the weekly sweep the moment it exists.

Verified in both directions: resetting the field to `2` reproduces the historical bug and the check
reports *field says 2, comments document 7*. Had it existed on 2026-09-07 it would have failed on the
first run after CR-034.

## [1.37.2] - 2026-09-12

### Fixed

- **`contract_version` corrected 2 → 7 (CR-044).** The field had never been changed since the file
  was created; CR-034 through CR-038 each documented a bump in a comment without touching the value,
  and Marvin's notes described version 6. Nothing reads the field back, so nothing caught it.
- Comment block reordered descending, with a correction note recording that no client was ever
  served 3, 4, 5 or 6.

### Changed

- **`placement_classes`: PER_FOLDER presence may be CONDITIONAL (CR-040).** A folder declaring
  `workflows.task_ledger.mode` `external` or `none` legitimately has no `_tasks.yaml`; readers must
  not treat that absence as an empty or stalled folder. The `<folder>/_tasks.yaml` lifecycle says the
  same. Without this the contract and the skill disagreed, and the contract is what third-party
  clients read.

### Known gap

- Nothing verifies `contract_version`. The alignment check compares `core_skills_version` across
  three components and never looks at the contract version — which is exactly why it could sit wrong
  for five days. A follow-up should assert it against the highest bump documented in its own comment
  block.

## [1.37.1] - 2026-09-12

### Added

- **Allow-lines in the private push denylist (CR-043).** A line starting with `!` is an ERE whose
  matches are masked before any deny-pattern runs, for the narrow case where one identifier inside
  an otherwise-blocked domain is public by design. The hook enforces a left word-boundary itself
  (`(^|[^A-Za-z0-9_.-])`), so a longer label ending with the allowed one stays blocked.
  `scripts/privacy-scan.sh` applies identical semantics — the guard and its scheduled auditor must
  not disagree about what is allowed.
- **README links to the project's landing page** from the version line.

### Why

ERE has no lookbehind, so "block this domain except this one host" cannot be written as a regex
without enumerating an eleven-character label's mismatch positions. A fragile pattern in a
security control is worse than the gap it closes — so the exception became a mechanism, with the
boundary enforced by the hook rather than trusted to the pattern author.

## [1.37.0] - 2026-09-12

### Added

- **`workflows.task_ledger` — declared system of record per folder (CR-040).** Three modes:
  `local` (default, unchanged behaviour), `external` (work is tracked in a declared system —
  name, pointer and reference field required), `none` (summaries only). Config schema v1.3 → v1.4.
- **ops-base: *Task-ledger resolution*** — the rule, the mode table, the config shape, and the
  generalised one-item-one-home constraint.
- **ops-config schema** — `task_ledger` block with guidance on when each mode applies.
- **Sweep: two new findings replacing rot under `external` (CR-041)** — an incoherent declaration
  (missing `system`/`pointer`, or an unresolvable pointer), and the duplicate the declaration exists
  to prevent (a folder declaring `external` that still carries a local ledger).

### Changed

- **`/ops` resolves the ledger before touching it**, at four points: prep context gathering
  (Step P1), the `task_yaml` row of the update-files table (Step 5), task import (Step 9), and the
  create-if-missing fallback. Under `external`, no `_tasks.yaml` is read, created, or resolved via an
  ancestor; action items are split into implementation items (recorded by reference, and offered to
  be raised in the system of record when no reference exists) and coordination items.
- **`/ops sweep` check 2 resolves the ledger mode before judging a missing `_tasks.yaml` (CR-041).**
  `_insights.yaml` staleness is still checked in every mode — the knowledge layer is local wherever
  the work is tracked.
- **`/analytics pipeline` excludes non-`local` folders from tasks-per-meeting (CR-041)** and names
  them as *external ledger* instead of leaving a zero that reads as a gap. It does not read the
  external system.

### Why

The ancestor walk was the dangerous half. Creating an unwanted ledger is visible; silently writing a
folder's coordination items into a **parent's** ledger is not — they land where nobody looks, and the
folder reads as having no open work. Declaring the absence also separates *deliberate* from
*neglected*, which the sweep's ledger-rot check cannot otherwise distinguish.

CR-041 ships with CR-040 rather than after it: a declaration the two *reading* skills do not
understand would have reported a correctly-configured folder as broken in its first weekly sweep, and
a check that cries wolf stops being believed before it is ever right.

## [1.36.1] - 2026-09-08

### Added
**Generated-view isolation (CR-038).** Placing one new file surfaced a rule that was
missing. A per-folder situational view — meeting cadence, insight counts, open items —
would obviously be `<folder>/_status.md`: underscore, because the user reads it. That
satisfies CR-034 but creates a circularity, since `.md` files in those folders are scanned
by several skills, so a generated view can be read back as source and synthesised into a
view of itself.

The first fix considered was a `skip_scan:` flag. **CR-033 already proved that fails** —
four skills reached `.handoff/` despite an explicit skip-list, because they globbed on the
`YYMMDD-` prefix instead of consulting the list. A markdown file sitting among meeting
documents is *easier* to hit by accident than one in a dot-folder.

`.knowledge/wiki/` solved this structurally. Applied at folder scope:
**`<folder>/.status/current.md`**. The dot does not mean rarely read here — the user opens
it deliberately. It means **unreachable by scanners**, a third meaning distinct from both
dormant and blocked.

**System-file language (CR-038).** System and structure files carry English names
regardless of content language: `_config/priority.md`, `_config/naming-prefix.md`,
`_inbox/_frame.md`, `.status/current.md`. Forward-looking, with two declared exceptions —
derived registers read by scripts, and generated wiki articles that keep the language of
the corpus they summarise.

### Changed
- Three files renamed to English; twenty files updated, zero broken links.
- Naming that repeats the path is rejected: `status-<contact>.md` inside
  `<contact>/.status/` states the identity twice and breaks when a folder is renamed —
  which happens when a person's meeting series moves between organisational axes.

### Noted
A preparation document had reached **337 lines across ten sections**, each already tagged
`[DECISION]` / `[MUST RESOLVE TODAY]` / `[IF TIME ALLOWS]`. The structure was sound but not
**surveyable** — finding what had to close that day meant paging through the file. The fix
is neither a summary nor a second file, but a table of what already exists, one row per
section, ordered by urgency rather than number, placed first. Recommended as a mandatory
opening section in `preparation`.

## [1.36.0] - 2026-09-07

### Added
**Prefix conventions and dot-surface levels (CR-034).** `ecosystem.yaml` now states the
rule that governed both prefixes in practice but was never written down: **the prefix
answers whether the surface is READ in everyday work.** Underscore = read routinely,
dot = read rarely or never.

**Read frequency and write ownership are separate axes.** `_insights.yaml` settles it:
machine-written by `/insights`, yet underscored, because several skills read it
automatically — **generated does not imply dot**. Write ownership becomes its own declared
property per path, since a generated surface edited by hand loses its next regeneration
silently.

**`.knowledge/` is declared a known exception.** It is read frequently and its `INDEX.md`
is the documented first stop for knowledge questions, so the rule says underscore; it
keeps the dot for compatibility with CR-027 and every `[[wiki]]` link. Stated with its
reason rather than hidden behind a rule it breaks — and it is **not** blocked, its
constraint is write-side. Mapped from 9 underscore folders, 7 dot folders,
**77 `.archive` folders** and 2 269 prefixed files.

Dot surfaces are now a **typed category** rather than a list of names — dormant
(`.archive/`, `.notes/`, `.ephemeral/`) versus blocked (`.transcripts/` read-block,
`.handoff/` total block, `.knowledge/wiki/` generated). A new blocked surface inherits the
behaviour without patching each skill.

**Audit lifecycle.** An audit lives in `_inbox/` only while in use; once its decisions are
executed it moves to `_inbox/.archive/`. An audit left in place becomes a competing source
of truth against the working document. `_inbox/` normally holds at most three files —
CR-025 forbids dwelling in principle but never measured it.

**Stale is not junk.** Outdated material is archived; material with no destination goes to
`.ephemeral/` and may die.

**`CONTEXT.md` declared as a root singleton (CR-036).** A vault's `INDEX.md` answers
*where things live* — but nothing answered *what applies right now*: which track is
full-time, which is paused, which commitments are the author's own hands-on work rather
than something they steer, which decisions are open and against what deadline. That
context was spread across a personal goals file, a week-anchor fragment and several
registers, so orienting in it meant reading four places.

`CONTEXT.md` is hand-written, updated when something material changes rather than on a
schedule, and **singleton by the CR-036 test**: there is one context, not one per folder.
It carries the frame, the operative commitments that compete for the same resource, what
is blocked on others, and the open decisions — and defers all counts to their sources,
which always win.

**Contract audit against a live vault, and three fixes.** Running the levelled rules over a
real vault found one **invariant breach** the flat list had never surfaced: a second
`_outbox` inside a folder one level down, holding an unsent package weeks old. The
exemption declared in that folder's `_ops.yaml` covered a *different* path — so nothing
had flagged it. Invariants admit no exception: the package moved to the root `_outbox`,
the folder is gone.

**`.handoff/_archive` is now a declared exception** rather than prose. It keeps its
underscore against *archive-is-always-`.archive`* because `.handoff/` carries a total block
(CR-033) — no skill touches the surface, including to rename it. Exception by necessity;
per CR-037 an exception must be **named** in `exceptions:` to be valid, and it was not.

**The `_inbox` ceiling was a defect in the rule, not the vault.** It counted all files,
then the CR-035 migration legitimately added four system files. Corrected: the ceiling
counts **content** files; declared system files (`_capture.md`, `_frame.md`, `_inbox.yaml`,
`_tasks.yaml`) are infrastructure of the surface, not material passing through it.

**Rule hierarchy and conflict resolution (CR-037).** `vault_conventions.rules` had grown to
**thirteen rules from seven CRs in a flat list** — nothing stated which was stronger, what
happened when two applied to the same surface, or how a tool should weight a violation.

**This failed in practice the same day:** `prefix_conventions` said dot means "not read in
everyday work" while `dot_surface_levels` listed `.knowledge/` as blocked and generated.
Both applied, they disagreed, and the inconsistency shipped in a commit before a reader
caught it.

Three levels, each rule declaring its own: **invariant** (never broken, no exception
possible), **rule** (holds generally; exceptions must be **named** in `exceptions:` and
justified), **guideline** (intended shape, judgement may override). Current split: 6 / 6 / 1.

Conflict order: higher level wins · within a level the more specific wins · a declared
exception beats the rule it exempts, only for the named surface and never against an
invariant · **two rules of equal specificity in conflict is a contract defect — report it,
do not choose.**

A rule without `level:` is a contract defect rather than a guideline by default: the
absence must be loud. This also lets a sweep weight severity **from the contract** instead
of a hardcoded list, and makes exceptions auditable — a second undeclared exception now
shows as a violation instead of passing as precedent.

**File placement classes and singleton surfaces (CR-036).** CR-010 declared *which* files
the suite produces but never **how many of each, or where** — CR-025 answered it for
`_inbox`/`_outbox` alone, leaving everything else to imitation. Counts showed the drift:
**269 `README.md`**, **174 `CHANGELOG.md`** of which **130 sit in folders with no
`.archive/`** — history kept where nothing is retired.

Three classes: **singleton** (exactly one, at root — a second instance is a finding),
**per_folder** (every folder of its kind), **per_boundary** (where the boundary applies).

**The singleton test is principled, not a headcount:** *would a second, folder-scoped
instance defeat the reason the surface exists?* `.handoff/` is outward-facing and holds no
vault links, so a scoped copy would make the snapshot inherit a context it is built to
survive without. `.knowledge/` synthesises across sources, so a scoped copy would prevent
the synthesis that justifies the layer.

**`.transcripts/` flagged** — it carries a read-block and exists in two places; two blocked
surfaces are harder to enforce than one. Not resolved: moving read-blocked content needs
explicit authorisation and must never be done by a skill on its own.

**`_tasks.yaml` as source of truth for the personal working document (CR-035).** Supersedes
CR-022 in part. The markdown working document had grown to 438 lines with a **273-character
median task line** and 56 % non-task content — every row carried task, history, reference
data and reasoning in one sentence, which markdown cannot separate.

Tasks move to `_inbox/_tasks.yaml` (standard v2 schema plus `triage_id` to preserve
external-sync identity); the markdown file becomes a **generated view** showing only
overdue, today, tomorrow, P0/P1 without a date, and the coming week. `_inbox/_capture.md`
is the free-form write path — the original "door, not a dwelling" intent applied to tasks.

Median `task:` length dropped **273 → 87 characters**; the view went **438 → 52 lines**.

### Changed
- `vault_conventions.rules`: `yaml_naming` **replaced** by `prefix_conventions` rather than
  supplemented, so there is one description instead of two overlapping ones.
- `_inbox/<working-doc>.md` declared **generated** — tools must no longer write to it.
- Contract version noted as 3 in the header comment.

## [1.35.1] - 2026-08-28

### Fixed
- **`.handoff/` enforcement completed across the remaining scanning skills (CR-033).** The v1.35.0 contract added the skip to every skill that names an explicit skip-list, but four skills discover files by other means and were still exposed. Frozen handoff snapshots use the same `YYMMDD-` filename prefix as meeting documents, so they matched: **`/preparation` Step 2.5** globs `YYMMDD-*.md` across the vault for lateral mentions — snapshots would have been offered as cross-references, which also violates the rule that snapshots are never referenced from living documents; **`/daily-dashboard`** scans all vault-root subdirectories for `YYMMDD-*.md` on the target date — snapshots would have surfaced as meetings. Both now carry an explicit never-scanned list.

### Changed
- **Boundary documented against the two skills a handoff is most easily confused with.** `/outbox` gains a short section stating the distinction: an outbox item is addressed to a *person* and has a send event, an expected reply and a resolution; a snapshot is addressed to a *future work session*, is never sent, and resolves only when a human opens it. `/tasks` gains the matching rule: a snapshot is context, not intent — it never generates a task, and if its subject should become work the user decides that and the task states the subject in its own words rather than linking the snapshot.

## [1.35.0] - 2026-08-28

### Added
- **`handoff` skill (`/handoff`) — frozen, self-contained context snapshots (CR-033).** A new artefact class for a bounded subject that belongs to *different* work than the conversation that produced it. Previously such material had three bad homes: buried in a meeting summary the next session will not find, copied into a living document that then carries content it does not own, or dropped into `.ephemeral/` where it is allowed to die (CR-024). `/handoff` writes it to `<vault>/.handoff/` as a self-contained document — no wikilinks, no relative paths, readable by someone with no vault access. **The defining property is non-delivery:** an outbox item is sent, a task is executed, a handoff is neither. Nothing in the suite picks it up — no parse, index, summarise, sweep or lint; no task generated, no dashboard entry, never auto-archived. A human opens it and starts new work from it. Isolation is the point: the receiving session gets exactly one subject with no adjacent threads bleeding in. Six contract rules (frozen, self-contained, bounded, not indexed, read on explicit request only, not archived), numbered sections closing with what was still open at capture time, and — where the source was confidential — an explicit boundary block at the top stating what may be shared onward, what may not, and whether the source may be named, so **the constraint travels with the content**. Subcommands: `list`, `read <name>`, `help`. Registered in `ecosystem.yaml` `vault_conventions` with an explicit skip instruction for every other skill. See `docs/proposals/CR-033-handoff-snapshots.md`.

## [1.34.0] - 2026-08-28

### Added
- **External-counterpart preparation (CR-032).** `/preparation` produces a walk-in card plus deep dives (CR-005) — right for internal meetings, insufficient when the counterpart is external. An external preparation asserts claims about a person the author has not verified (mandate, tenure, who they need sign-off from), and being confidently wrong about that is expensive in the room. Six mechanisms now apply **only** to external counterparts (contact folders classified `professional`/`confidential`, `_customers/`, `_partners/`, any first contact): an inline **`[UNVERIFIED]` marker** carrying the CR-015/CR-016 convention into preparation; **source-conflict resolution** that states the conflict, reasons about which value is implausible, and issues an explicit instruction about what may be said in the room; **reliability grading** against comparable prior preparations in the same folder; a per-counterpart **sensitive-ground** negative list (distinct from "if they push back" — that is a response, this is a prohibition); a **branched opening** that may instruct the reader to abandon the prepared agenda when the premise is invalidated; and a **what-they-are-measured-on** line. Additive and scoped — internal preparation is unchanged, no new sections, no second file. Behavioural-signal inference (reading calendar or mail activity as buying intent) is explicitly out of scope. See `docs/proposals/CR-032-external-counterpart-preparation.md`.

## [1.33.3] - 2026-07-27

### Added
- **Triage external-mirror contract (CR-017).** `/inbox triage` gains a documented, optional hook for mirroring the triage doc's *today/tomorrow* items to an external actions surface. Two directions, both human-gated: **push** (preview → one-way additive, deduped, never invents dates) and **reconcile** (read the surface back → *propose* `[x]` on matching triage lines, human approves before any write). The triage doc stays the system of record — no auto-merge, no hidden IDs. Documentation only: this repo ships the contract (gated + secret-free + triage-path read from the registered `file:`), never provider code — the actual integration is a local, per-vault script with its credential and target IDs outside the repo. Absent local config the mirror does not exist. See `docs/proposals/CR-017-triage-external-mirror.md`.

## [1.33.2] - 2026-07-27

### Added
- **`/analytics pipeline` — the outcome layer (CR-031).** The document counts were never the full picture: a meeting's outcomes live in structured files the skill refused to touch. Live use surfaced the gap ("is that actually the full picture?") — answering it required four sources outside the scan: insight entries (`date:`/`type:` in `_insights.yaml`), tasks created (`created:` in `_tasks.yaml` v2), dated CHANGELOG bullets (which carry the original meeting date, making them the best longitudinal outcome proxy), and outbox packages. The new subcommand traces the whole chain **input → meeting docs → outcomes** as a grouped table with quarters as columns, derived ratios (insights/tasks/changelog entries per meeting), and per-day averages including **active-day density** (active days / calendar days — in practice the strongest adoption signal). Reports are two-part by contract: Part 1 Overview (headline totals + numbered interpreted findings + mandatory measurement notes), Part 2 Deep dive (the tables). The "metadata only" principle is refined to **metadata and structured fields**: field-level regex scans only, prose never read — entry contents remain the visualisation app's domain.

### Changed
- **Overview gains active-day density** — active days / calendar days for the current quarter plus files per active day; the gap between files/day and files/active-day shows whether growth comes from busier days or fewer idle days.
- **Classification fixes:** `sammanfattning`/`summary` added to the meeting keyword list (descriptive summary filenames were falling to uncategorized), and dual-mode `agenda`/`facilitator` docs (CR-018) get their own class instead of falling through.

## [1.33.1] - 2026-07-10

### Added
- **Guard modes + rollout to sibling repos (CR-030).** The pre-push hook gains `git config guard.mode secrets-only`: keys/tokens/private-key blocks only, no denylist requirement, no allowlist — the right regime for private repos whose legitimate content includes infra details (internal IPs, credential-idiom documentation) that full mode would false-positive on, which would train `--no-verify` habits (guard theater). A cross-repo audit found zero keys ever committed anywhere; public repos verified clean; private repos now carry secrets-only, public ones full. Any repo installs the shared hook via an absolute `core.hooksPath` pointing at this repo's `scripts/githooks`.

## [1.33.0] - 2026-07-10

### Added
- **Invented-examples allowlist + scheduled repo privacy watch (CR-029).** The inversion that makes "never reveal names in examples" mechanically watchable: real names can never be fully enumerated, but allowed FAKE ones can. New `scripts/privacy-scan.sh` (three layers: built-in secret patterns, private denylist, and **allowlist enforcement** — every name-like token in the repo (contact slugs, dated send-slugs, Name-Name filename pairs, `display_name` values) must fully match `scripts/githooks/allowed-examples.txt`, a public list containing only invented names). The pre-push hook now blocks unknown name-like tokens in outgoing lines even when no denylist knows them; `/ops sweep` check 8 runs the scan weekly over the whole tree via `workflows.sweep.privacy_scan.command`. Baseline run adjudicated every existing token (all confirmed invented) and genericized two remaining real-name example lines the history audit had classed as benign. Adding an allowlist line is a conscious act: confirm invented, never borrowed.

## [1.32.0] - 2026-07-10

### Changed
- **Evolution artifacts are local-only (CR-028).** `/insights propose` and `propose apply` now write to `workflows.knowledge_extraction.evolution.proposals_path` (new config, default `<vault>/.skill-evolution/proposals/`, vault-relative) instead of `docs/proposals/` in this repo — generated proposals derive from vault data and never belonged in public territory. `/insights status` reads the same path. The repo's `docs/proposals/` remains only the generic CR index.
- **Example hygiene:** a history audit (all 43 commits, every added line) found zero secrets ever committed, but a handful of real-looking example slugs in old skill docs; all genericized at HEAD to invented names. The gap they demonstrate — real identifiers a denylist has never heard of pass every regex — is addressed by the mandatory review step below. History rewrite deliberately declined (low sensitivity, high disruption).

### Added
- **Semantic release review (CR-028)** — mandatory RELEASING.md step between commit and push: read the outgoing added lines against the data-classification table and answer three questions (does anything identify a real person/org/deal; does any example look copied rather than invented; does any incident description reveal its source rather than its class). Any yes → rewrite generically + extend the private denylist. The pattern guard is the mechanical floor; this is the judgment layer above it.
- **RELEASING.md: server-side backstop + fresh-clone posture documented** — GitHub secret scanning/push protection as the always-on floor for clones without the local guard; per-clone guard installation called out as a pre-first-push requirement, now also reminded by `/update-skills install` (step 4b) for repos shipping `scripts/githooks/pre-push`.

## [1.31.0] - 2026-07-10

### Added
- **Knowledge synthesis: `/insights synthesize` + the wiki layer (CR-027).** The insights corpus was write-heavy and read-poor: atomic YAML entries accumulated (1,267 across a production vault) but nothing rendered them *readable*. Inspired by the personal-knowledge-OS pattern (capture → LLM-compiled wiki → auto-maintained index the LLM reads instead of RAG), the new subcommand clusters insights **semantically and vault-wide** (deliberately unlike compile Pass 2's mechanical per-folder matching — the first real compile run confirmed token-overlap yields zero promotions on prose summaries) and writes topic-named living articles to `<wiki_path>/<slug>.md`: `sources:`/`updated:`/`related:` frontmatter, synthesized prose with tensions and open questions, Obsidian wikilinks, verbatim quotes with attribution. `<vault>/.knowledge/INDEX.md` is the auto-maintained master index — sessions answering knowledge questions read INDEX first, then only the relevant articles; no retrieval infrastructure. Idempotent refresh from new insights; `<!-- human-edited -->` articles are never auto-updated (flag once, respect the answer); vocabulary is canonicalized at synthesis (known ASR-legacy terms written correctly — source entries untouched); topics matching a registered vertical LINK to it instead of duplicating. New config block `workflows.knowledge_synthesis` (enabled / article_threshold / wiki_path); `vault_conventions` entries for `.knowledge/wiki/` and `.knowledge/INDEX.md`. Shipped as an explicit experiment: the follow-up knowledge-lint CR is gated on the wiki proving useful in practice.

## [1.30.0] - 2026-07-08

### Added
- **Release process + privacy push-guardrails (CR-026).** The vault this suite operates on is live production data while this repo is public — until now the boundary was held by discipline (an ad-hoc leak-scan grep before push), which is a rule without enforcement. Three layers now: (1) **write generic by construction** stays the primary rule; (2) **`scripts/githooks/pre-push`** is the fail-closed backstop — scans every added line in the outgoing range against built-in secret patterns (API-key prefixes, private-key blocks, internal IP literals, credential idioms) plus a **private denylist** of real identifiers read from `git config guard.denylist` (the list lives outside the repo, next to the private CR archive; missing list = push blocked); (3) **`docs/RELEASING.md`** codifies the process — data classification, the per-CR flow (private spec updated *in the same session*), when to push (per release commit, same day), and when to update the webpage/Marvin (on every `core_skills_version` change, nagged by the alignment check / sweep check 8). Install per clone: `git config core.hooksPath scripts/githooks` + `git config guard.denylist <path>`. Verified with pass, fail-closed, and injected-leak tests. `git push --no-verify` remains the documented conscious override.

## [1.29.0] - 2026-07-08

### Added
- **Structure conformance as `/ops sweep` check 9 (CR-025).** CR-010 declared the single-inbox/outbox rule and `/ops status` got a health step for it — which failed in practice for the two familiar reasons: no scheduled reader, and exact-name matching while reality drifts through *variants*. A live vault was found carrying an active stray org-level `_outbox/` (invisible to `/outbox list`, so the central pending list lied), a dead `.inbox` scaffold, and an `_outbox-archive` variant — two of the three invisible to the exact-match check. Sweep check 9 now scans with a **fuzzy matcher** (`_inbox`/`_outbox`/`.inbox`/`.outbox`/`*inbox*`/`*outbox*`/localized `inkorg*`/`utkorg*`, case-insensitive), flags everything except the vault-root pair including empty scaffolds, and offers fixes routed through the normal `/inbox`/`/outbox` flows (never auto-merged). New `workflows.sweep.structure_exemptions` config records deliberate exceptions once — exempt paths report as a one-line note, not a finding. The `/ops status` vault-health step is upgraded to the same matcher + exemption list.

## [1.28.0] - 2026-07-08

### Added
- **File-drop lifecycle: `_inbox/.files/` (CR-024).** `_inbox` is a door, not a residence — and until now the door only accepted text and audio. `.files/` generalizes the `.audio/` pairing pattern to any **input file with a vault destiny** (a PDF to summarize, a CSV that becomes project data, media that will accompany content): drop the file, `/inbox` registers a paired stub with a type-based classification guess, processing runs the right skill with the file as input, and the source file **moves with its output** — to the target folder's `.attachments/` or to `_inbox/.archive/.files/`. Orphan file drops surface in `/inbox status` like orphan audio. Size guard: >~25 MB files are flagged and offered process-in-place + reference-stub archiving instead of moving blobs through synced folders. New `vault_conventions` entries for `_inbox/.files/` and `.ephemeral/`; `contract_version` stays 2.
- **`.ephemeral/` contract (CR-024).** The counterpart boundary, now stated in ops-base: `.ephemeral/` is the one never-delete exception — disposable working material with **no vault destiny**, never input to vault content, never referenced from vault files, aged out by sweep check 6 after 14 days. The routing rule becomes a one-second conscious choice: *vault destiny → `_inbox/.files/`; no destiny → `.ephemeral/`.* Anything in `.ephemeral/` that turns out to matter exits through `_inbox/.files/` like any other input.

## [1.27.0] - 2026-07-08

### Added
- **Contract alignment as `/ops sweep` check 8 (CR-023).** `ecosystem.yaml` (CR-010) made the suite's contract explicit and `check-ecosystem-alignment.sh` made drift detectable — but the script only ran when a human remembered it, and external components sat six releases behind while it reported `[DRIFT]` to nobody. Sweep now runs the configured alignment command (`workflows.sweep.alignment_check.command`, new optional config block) read-only and reports each `[DRIFT]` component with expected-vs-actual version plus a pointer to the update runbook (now documented in the script header). `[SKIP]` verdicts (unreachable mount, missing checkout) are reported as *unverified*, not clean — an unreachable component is itself a finding and has previously hidden drift. Absent config → check skipped silently (maintainer tooling, not consumer-vault behavior). No auto-fix: cross-repo version references and live deploys stay human-confirmed. The alignment command remains the single source of truth for the component list; sweep is the scheduled reader that guarantees its output is seen.

## [1.26.1] - 2026-07-07

### Changed
- **`<!-- secret-ok -->` opt-out for the triage no-secrets rule (CR-022 amendment).** The owner may deliberately keep a credential inline in the triage doc; a line ending in `<!-- secret-ok -->` records that decision, and `/inbox triage refresh` + `/ops sweep` skip it instead of re-flagging every run (mirrors the `<!-- no-normalize -->` convention). Flag once, respect the answer. Surfaced immediately by live usage: the rule as shipped would have nagged on credentials the owner had explicitly chosen to keep.

## [1.26.0] - 2026-07-07

### Added
- **Triage working-surface contract (CR-022).** `docs/schemas/inbox.md` gains a "Working documents & the triage surface" section: a working doc lives in `_inbox/`, registered with `type: working_doc` / `status: keep` / tag `do-not-process`, exempt from the capture lifecycle; the **triage doc** (at most one per vault) is the canonical case — a rolling human sorting surface with a defined section vocabulary (INKORG/INBOX, PRIO/NOW, DENNA VECKA/THIS WEEK, SENARE/LATER, UPPFÖLJNINGAR/FOLLOW-UPS, BESLUT/DECISIONS), bracket-tagged checkbox bullets (`[Möte · X]`), a week anchor, a KLART done-archive, a graduation rule (one item = one home: a bullet that becomes real folder work MOVES with a link, never forks), and a no-secrets rule. Design principle stated in every touched skill: **skills adapt to the triage doc; the triage doc never adapts to skills** — it stays markdown, human-ordered, never auto-processed. Motivated by live usage where a hand-rolled triage file organically became the personal system of record while the structured root task file rotted.
- **`/inbox triage [refresh|status]` (CR-022).** Mechanical upkeep only, explicitly invoked: `refresh` updates the week-anchor date/week tokens (standing context preserved verbatim), moves `[x]` bullets to `_inbox/.archive/YYMMDD-triage-klart.md`, reports INKORG items unsorted >7 days, and flags plaintext-credential lines (report, never auto-remove). Never reorders, rewords, or re-buckets — sorting is the human's thinking step. `/inbox process all` now explicitly skips working documents.
- **Preps read the triage doc (CR-022).** `/preparation` (new Step 2.4) and `/ops prepare` (Step P1) scan the triage doc for open bullets whose bracket-tag second segment resolves to the meeting's contact/participants, pull them into agenda/open-actions, and stamp each pulled bullet `→ i prep YYMMDD` — the only write allowed, one-line suffix. Closes the previously by-hand collection loop.
- **Triage as task-import target (CR-022).** `/transcript` Step 4 and `/ops` Step 9 task import offer "append to triage INKORG (with source link)" for personal/ad-hoc action items with no natural org/project folder — matching observed behavior instead of feeding per-folder ledgers that go stale. One item = one home.
- **`/daily-dashboard` Triage section (CR-022, read-only).** Links the doc, inlines open PRIO items, shows DENNA VECKA bucket counts and INKORG count. Same read-only principle as Rolling Plans; applies in both generic and org mode. Omitted entirely when no triage doc is registered.
- **`/ops sweep` seventh check: triage hygiene (CR-022).** INKORG unsorted >7 days, unarchived `[x]` items, stale week anchor, plaintext-credential lines; offered fix is `/inbox triage refresh`.

## [1.25.0] - 2026-07-07

### Added
- **Filename slug policy (CR-021).** ops-base General Naming Rules is now an explicit slug contract: keep å/ä/ö in filenames (never transliterate, never digit-substitute, never mix policies within one filename), `YYMMDD-` prefix always (ISO only via explicit folder CLAUDE.md), mandatory role keyword (`samtal`/`förberedelse`/...) so file role stays machine-readable, names Capitalized / other tokens lowercase. `/transcript`, `/preparation`, and `/ops` now run the CR-007 driftword check against the *slug* before saving -- filenames were the one surface CR-007 never covered. New `/ops normalize --filenames` opt-in backfill renames drifted files and rewrites inbound references (CHANGELOG, README, supersede stamps, wikilinks); dry-run first. Existing files are never renamed implicitly.

## [1.24.0] - 2026-07-07

### Added
- **`/ops sweep` -- closure/staleness audit (CR-019).** Skills append reliably but never reconcile; audits keep refinding the same closure-debt classes. New read-only subcommand detects all six in one pass: (1) index lag (README vs newest file/CHANGELOG head), (2) ledger rot (stale `_tasks.yaml` with open tasks; `_insights.yaml` never/stalely compiled via the CR-020 `last_compiled` stamp), (3) migration corpses (live-looking artifacts superseded by a move), (4) outbox aging (sent-but-unarchived, manifest-less, >30d pending), (5) sync duplicates (`* 2.*` with base present -- report only, never auto-delete), (6) unrouted residue (`unsorted/`, stale `.ephemeral/`, root paste files). Report-only; every fix is offered, none applied automatically. Suitable for a weekly scheduled run delivering into `_inbox/` triage.
- **Retirement Convention in ops-base (CR-019).** Any relocation of a living artifact MUST leave a tombstone at the old path (`> **Flyttad (YYMMDD):** se [new-path]`), log the move in CHANGELOG, and update stale pointers the skill created. Prevents the migration-corpse class at move time; `/ops sweep` catches violations after the fact.
- **`/outbox archive --all-sent` (CR-019).** Batch mode over the single-folder archive flow: collect all `skickad` items, confirm the selection up front, run the standard steps per folder (per-folder judgement calls still asked individually), one summary report. This is the fix `/ops sweep` offers for outbox aging.

## [1.23.0] - 2026-07-07

### Added
- **Template contracts + shape lint (CR-018).** Recurring meeting series erode format by *silent template forking* -- one deviating file re-seeds the whole series, and every later file is internally consistent, which is why per-file review never catches it. New `workflows.meeting_templates` registry (org or folder config) declares per-series shape contracts (`match` glob, `headings`, `action_table`); a `default` contract (CR-006 canonical order + strings table headers) always applies. `/ops` and `/transcript` verify three things as the last pre-save step: H2 heading sequence, action-table header row, and the empty-Beslut marker (previously mandated but never checked). `mode: warn` (default) saves + reports the diff + logs an `edge_case`; `strict` asks first. Deliberate format changes are made by editing the contract -- an accidental fork becomes an explicit, reviewable decision.
- **`/ops lint <folder>` (CR-018).** Read-only contract check across existing files, grouped by series and first-deviating date ("this series forked at YYMMDD"), with the two resolutions spelled out: amend the contract (accept) or fix the files.

## [1.22.0] - 2026-07-07

### Added
- **People roster (CR-017).** New optional `people:` block in ops-config (org and folder-local): `canonical` + `aliases` + `role` for recurring persons who are neither in `team[]` nor have a `_contacts/` folder -- exactly the long tail ASR garbles most. Name resolution in `/transcript` and `/ops` now checks the roster first; the CR-016 known-entity set includes it.
- **Committed-spelling consistency check (CR-017).** CR-016 verifies names against *configured* entities but has no memory of what the pipeline previously committed -- so an ASR variant of an established name sails through as a plausible new name, and one person ends up spelled three ways across consecutive documents of the same series. New pre-save check in `/transcript` (and `/ops`, including before CHANGELOG/README writes -- changelogs are how misspellings propagate): scan the target folder's ~10 most recent files + CHANGELOG for near-miss variants (edit distance ≤2, initial-letter swaps) of draft names; use the established spelling when it resolves via a roster, flag both forms (`"X" -- tidigare skrivet "Y" (YYMMDD) -- samma person?`) when it doesn't, never silently introduce a third variant. The same mechanism covers *contextually anomalous domain terms* (a real-word ASR mishearing invisible to both spellcheck and entity matching). Recurring flags for one name = the signal to add it to the roster. Logs `edge_case` on flag, `correction` on user fix.
- **`/ops normalize --names` (CR-017).** Opt-in backfill applying the roster (aliases → canonical) across a folder's files and CHANGELOG, each substitution confirmed.

## [1.21.0] - 2026-07-07

### Changed
- **Insights privacy rule formally retired (CR-020).** The 2026-04-07 audit retired the "never include personal/company names in `summary`/`rationale`/`tags`" rule, but the skill text still mandated it -- leaving it neither enforced nor removed while ~10% of a real corpus "violated" it. The rule is now replaced everywhere (`/transcript` Step 3.5, `/insights`, `/ops` Step 5.5) by a *reusability preference*: names allowed; prefer name-free `summary`/`tags` when the insight generalizes; names in `rationale` always fine (quote attribution lives there by design); classification-aware rendering stays with the visualisation app (CR-009).
- **`quote` formally canonized as an insight type (CR-020)** in the `/insights` quick-reference and lifecycle rules (it was already in `/transcript` Step 3.5; it is exempt from rule-promotion). `/insights reprocess` now creates new files as `version: 2`, not `version: 1`.

### Added
- **Write-time vocabulary guard (CR-020).** Before any `_insights.yaml` write (all writers): `type` must be canonical (known past drift -- `decision-pattern`, `principle`, `outcome`, `design` -- maps to nearest canonical), `confidence` limited to `hypothesis|rule` (a re-confirmation bumps `confirmation_count`, it does not rename confidence to `high`/`confirmed`), dates YYMMDD never ISO, integer ids with `next_id` maintained, max 5 tags. Fix silently when unambiguous, ask when not.
- **`/insights normalize [path] [--apply]` (CR-020).** One-shot schema migration for drifted files (dry-run by default): ISO dates → YYMMDD, string ids → integers (old id kept as `legacy_id`), missing/non-canonical types inferred/mapped (tagged `type-inferred` when ambiguous), non-canonical confidence remapped, legacy field shapes (`added:`, string `source:`) restructured, `superseded_by`-vs-`status` inconsistencies fixed, missing `version`/`next_id`/`last_updated` added, tags capped at 5. Structure and vocabulary only -- entry text stays untouched (content remediation remains `/ops normalize`).
- **Compile freshness stamp (CR-020).** `/insights compile` now writes top-level `last_compiled: YYMMDD` into every file it scans (additive; older readers ignore it), making "compile never ran / is stale" detectable by `/insights status` and `/ops sweep`. Insights corpora are write-heavy by design; the stamp keeps the synthesis half of the loop honest.

### Rationale
- All five 2026-07-07 CRs (017-021) come from a comprehensive private audit of ~4 months of heavy skill usage across a production vault (~250 skill-produced files/month). Recurring result: capture-side conventions (CR-006/007/015/016) held at near-100% in new output, while the failure modes moved to name canonicalisation across documents, silent template forking in recurring series, schema drift from pre-CR writers, and closure loops that never ran. CR specs with vault-specific evidence are tracked privately outside this repo (see docs/proposals/README.md).

## [1.20.1] - 2026-06-27

### Added
- **`/transcript` Step 2.5: silent raw-transcript archive.** The skill now always saves the verbatim raw input to a central `.transcripts/` folder in the vault root (sibling to `_inbox`/`_outbox`), as plain readable markdown named `YYMMDD-...-raw.md` (mirrors the summary stem). The raw file carries frontmatter linking back to the summary and every file the run created (`summary:`, `created_files:`); the summary gets a discreet `raw:` back-link. Multiple recordings merged into one summary are stored in the same raw file with separators. A **read-back lock** governs the folder: files in `.transcripts/` are never read back, quoted, re-summarized, or fed into `_insights.yaml`/summaries unless the user explicitly asks for the raw material. The CHANGELOG never links the raw file. Step 0.5's insights-walk now skips `.transcripts/` alongside `.archive/`/`clones/`. Purely additive doc behaviour — no schema change.

## [1.20.0] - 2026-06-05

### Added
- **Proper-noun verification (CR-016).** New "Proper-noun verification" section in `skills/transcript/SKILL.md`. Name Resolution corrects the *spelling* of names it can match; CR-016 covers the opposite failure -- a proper noun the transcriber garbled into a *plausible* token that matches nothing and reads fine. The skill now: (1) builds a known-entity set from `team[]`, `_contacts/*/_meta.yaml` (`display_name`/`aliases`/`company`), `terminology[].term`, and the filename; (2) resolves each person/company name to canonical spelling if matched, else marks it `Name?` or collects it into a `> ⚠ Namn att verifiera:` note instead of committing it as fact; (3) states the failure-mode principle -- invisible plausible substitutions cost more downstream than obvious garble, so scrutiny goes to proper nouns and semantic swaps; (4) logs an `edge_case` when flagging and a `correction` on user fix. No-op when every name resolves.
- **Step 4.5 `edge_case` example extended (CR-016):** "unresolved proper noun flagged for verification" added to the example list.
- **Preparation ASR-vocabulary hint (CR-016).** New one-line `{strings.preparation.recording_names}` hint in the `/preparation` walk-in card, reusing the entities the Step 2.5 cross-context scan already gathers -- suggests putting key proper nouns in the calendar event title so the transcriber's ASR has the vocabulary. New `preparation.recording_names` strings key in both language blocks of `skills/ops-config/base.yaml`.

### Rationale
- Surfaced from an independent field comparison of two Swedish transcription tools across four real meetings. Its thesis matches the skill's: intelligence lives downstream, so transcript word-fidelity is the axis that matters because errors propagate. The comparison validated CR-015 (merged-readable-paragraph output is the undiarized case the skill already fails safe on) and surfaced proper nouns as the one place tools fail and the skill lagged. CR-016 extends CR-015's fail-safe philosophy from owners to all proper nouns. Tool-specific branching and two-transcript reconciliation were deliberately left out (see `docs/proposals/CR-016-proper-noun-verification.md`). Prompt-only and additive; no contract/schema change.

## [1.19.0] - 2026-06-05

### Added
- **Undiarized-transcript owner safety (CR-015).** New "Speaker attribution & undiarized transcripts" section in `skills/transcript/SKILL.md`. Name Resolution fixes spelling but not *who said what*; many sources (Deep Thought paste, raw recorder export) arrive as a single unlabeled stream where action-item ownership can only be inferred. The skill now: (1) detects diarized vs undiarized input before assigning owners; (2) on undiarized input treats every owner as a hypothesis and fails safe -- writes `?` / `Name?` instead of a confident guess from a first-person cue; (3) runs a final owner self-check on the `Nästa steg` table before save; (4) logs undiarized input as an `edge_case` and user owner-corrections as `correction` (Step 4.5) so `/insights compile` can cluster the pattern.
- **Action Item Table rule extended (CR-015):** an owner cell holds a bare name only when an identifiable speaker explicitly takes the action; otherwise `?`. Consistent with the binary `?` rule already in CR-006.
- **Step 4.5 `edge_case` example extended (CR-015):** "transcript lacks speaker labels (owners inferred)" added to the example list.

### Rationale
- Surfaced from real use: a Deep Thought transcript with no speaker labels produced two confident-but-wrong action-item owners that the operator had to correct, while a Fathom recap of the same meeting (which has audio diarization) got them right. The gap was not format -- the owner/prio/deadline table already exists -- but that the skill committed to inferred owners with no confidence signal. CR-015 makes the skill fail safe instead. The durable root fix (diarized input) is noted in-skill but is an input-pipeline choice, not a skill change. Prompt-only and additive; diarized transcripts are unaffected.

## [1.18.0] - 2026-06-04

### Added
- **Rolling plans -- participant-triggered per-axis living docs (CR-014).** New optional `workflows.rolling_plans` config block: a list of living, shareable per-axis planning documents (`path`, `axis`, `participants`, optional `language`/`status`/`trigger`). Rolling plans are the **participant-keyed** counterpart to `verticals` (topic-keyed): a vertical is topic-longitudinal, a rolling plan is relationship/axis-longitudinal ("what's on now / next / later, and who owns what" for the workstream a 1-on-1 partner owns).
- **`/ops` Step 9 -- "Update Rolling Plans" post-processing.** After a meeting whose participants intersect a plan's `participants` (resolved via the standard name-resolution algorithm), /ops offers a yes/no/select update -- move completed rows into the just-written summary, add new NOW items in the owner column, reflect decisions. Missing target files are offered a scaffold from the new template instead of erroring. Enforces the golden rule **one item = one owner = one doc** and keeps each plan's "Sister documents" cross-link block consistent.
- **`/daily-dashboard` -- read-only "Rolling plans" surface.** In org mode, when `workflows.rolling_plans` is configured, the dashboard links each plan (with its `axis`) and optionally pulls the plan's NOW block. Read-only: the dashboard never maintains rolling plans (that is `/ops`).
- **Rolling-plan template** `skills/ops-config/templates/rolling-plan.md` -- generic, placeholder-driven scaffold used by the /ops scaffold path.
- **`vault_conventions` entry (CR-014):** `<folder>/rolling-plan-<facilitator>-<partner>.md` registered in `ecosystem.yaml` per_folder (writers `/ops`, user; readers `/ops`, `/daily-dashboard`, user).

### Documentation
- `skills/ops-config/schema.md` -- new "Rolling Plans (CR-014)" section (schema + field table + example).
- `skills/ops/SKILL.md` -- `workflows.rolling_plans` added to "What Config Controls"; `/ops status` now reports registered rolling plans (count + axes).

### Rationale
- Surfaced from real use: recurring 1-on-1s accumulate per-relationship, cross-meeting state that meeting summaries (point-in-time), verticals (topic), and `_tasks.yaml` (flat ledger) don't capture. Operators were hand-maintaining `rolling-plan-<facilitator>-<partner>.md` files and they drifted (same item in two plans, summaries updating while plans went stale). Reusing the verticals mechanism with a participant trigger makes the update a prompted, governed step instead of a manual habit. Fully config-driven and additive: an org with no `rolling_plans` sees no change.

## [1.17.1] - 2026-05-25

### Added
- **`/ops` Step 9 -- post-meeting priorities artifact (opt-in).** New subsection "Generate Post-Meeting Priorities Artifact" in the Post-Processing step. Produces a slim `YYMMDD-priorities-post-<meeting-type>.md` file alongside the comprehensive meeting summary, capturing the facilitator's working list (the team's actual day-to-day artifact) separately from the archive (the comprehensive summary). This makes post-meeting outputs symmetric with the pre-meeting dual mode (`agenda` + `facilitator`): pre-meeting has a two-layer pair, post-meeting now also has a two-layer pair.
- **`workflows.post_processing.priorities_artifact.enabled`** config key (default `false`, opt-in per org or project). When true, /ops generates the slim priorities artifact after the comprehensive summary is written. Source priority: (1) facilitator's post-meeting message verbatim if present, (2) top items from the action-items table if not, (3) skip if neither yields a clear priority list -- producing a slim doc that just restates the action-items table adds no value.

### Documentation
- **Symmetric layering documented.** ops/SKILL.md now describes both the pre-meeting two-layer artifact (single vs dual `preparation_mode`) and the post-meeting two-layer artifact (comprehensive summary + optional priorities) as symmetric patterns. Critical rules: bidirectional cross-references, anti-bloat (>1 page = trim), slim artifact is the working list (not a second summary), comprehensive stays comprehensive.
- **What Config Controls** table updated to reflect that `workflows.post_processing` now covers task import, dashboard refresh, AND the optional priorities artifact.

### Rationale
- Distinction surfaced from real use: comprehensive standup summaries are correct as archive material (searchable, traceable, complete) but too dense to be the team's working list. Facilitators were already producing a slim priority list (email / Teams message) as the de-facto working layer. The skill now formalizes this layering so the working list is captured as its own artifact, not buried inside the archive.

## [1.17.0] - 2026-05-10

### Added
- **CR-013: hypothesis → rule lifecycle for `_insights.yaml`.** New optional `confidence` field on insights (`hypothesis` | `rule`, default `hypothesis`), plus `confirmation_count`, `confirmations[]`, and `contradicted_by[]` for source-traceable promotion and demotion. `/insights compile` now runs three passes: (1) existing `skill_pattern` compilation, (2) hypothesis-to-rule promotion when ≥3 semantically similar hypotheses cluster in one folder, (3) rule-to-hypothesis demotion when a `correction` contradicts a rule. `/ops` and `/transcript` gain a Step 0.5 that walks the CWD's `_insights.yaml` chain, filters to `confidence: rule`, and injects up to 20 rules as a working-context preamble before the main step. `/insights status` extended with a "Confidence Lifecycle" section. Schema bumped: `schemas.insights: 1 → 2` in `ecosystem.yaml`. Bump is additive — schema v1 readers (e.g., current `core-skills-visualisation` build) ignore unknown fields.
- **`workflows.knowledge_extraction.evolution.demote_on_contradiction`** (default `true`): controls whether `/insights compile` runs the demotion pass.

## [1.16.7] - 2026-05-06

### Fixed
- **`md2pdf` Homebrew library discovery in non-interactive shells:** Added `_bootstrap_homebrew_paths()` that runs before `weasyprint` and `markdown` are imported. It prepends `/opt/homebrew/bin` (and `/usr/local/bin`) to `PATH` and `/opt/homebrew/lib` (and `/usr/local/lib`) to `DYLD_FALLBACK_LIBRARY_PATH` when those directories exist on the system. Two failure modes this resolves: (1) `weasyprint` import crashing with `OSError: cannot load library 'libgobject-2.0-0'` because the native pango/glib stack lives in `/opt/homebrew/lib` and dyld can't find it, (2) `mmdc` running but its internal `node` lookup failing with `env: node: No such file or directory`. Both happen when md2pdf is invoked from SSH sessions, cron jobs, or any shell where `~/.zshrc` hasn't extended PATH. Bootstrap is idempotent and a no-op on systems without those Homebrew prefixes.
- **`md2pdf` mmdc binary discovery:** New `find_mmdc()` looks for `mmdc` on `PATH` first, then falls back to common Homebrew locations (`/opt/homebrew/bin/mmdc`, `/usr/local/bin/mmdc`), Linux package locations, npm-global, and the highest-versioned nvm-managed Node install. Fixes the case where the binary is installed but unreachable via `shutil.which`.

## [1.16.6] - 2026-05-06

### Added
- **`md2pdf` autolinking of bare URLs:** `pymdownx.magiclink` extension is now loaded when `pymdown-extensions` is available, so raw URLs in prose become real clickable `<a>` elements in the PDF (previously they rendered as plain text). Hard-coded `[text](url)` syntax is still respected. Also avoids smartypants mangling URL fragments (which previously turned `--` inside long URLs into em-dashes).

### Changed
- **`md2pdf` task-list indentation:** `ul.task-list` and `li.task-list-item` no longer override `padding-left: 0`; task lists inherit the same `padding-left: 20pt` as regular `ul`/`ol`, so checkbox items align with sibling bullet lists in the same document.
- **`md2pdf` task-list checkbox layout:** Switched from `text-indent: -1.4em` to `display: inline-block` on the checkbox so it stays inline with the task text on a single line (previous version pushed the text to the next line).
- **`md2pdf` link CSS:** `a` elements now have `overflow-wrap: anywhere` and `word-break: break-word`, allowing long URLs to wrap across lines while keeping the entire URL as one clickable anchor.

## [1.16.5] - 2026-05-06

### Added
- **`md2pdf` task-list rendering:** `pymdownx.tasklist` extension is now loaded when `pymdown-extensions` is installed, so `- [ ] item` / `- [x] item` render as proper checkboxes (with custom_checkbox styling) instead of a bullet followed by a literal `[ ]` glyph. CSS in `style.css` removes the list bullet on `ul.task-list`, indents items uniformly, draws a square checkbox with a checked-state ✓ glyph, and keeps spacing consistent with regular bullet lists. Falls back gracefully (literal `[ ]` text after bullet, same as before) if `pymdown-extensions` is not installed -- the build always succeeds. Documented under Dependencies with `pip install pymdown-extensions` added to the first-time setup.

## [1.16.4] - 2026-05-06

### Added
- **`md2pdf` markmap mindmap support:** New ` ```markmap ` fenced block translates to a Mermaid mindmap before rendering. Heading levels (`#`, `##`, `###`) and bullets (`-`/`*`) become indentation -- `#` is root (depth 0), `##` is depth 1, etc. Bullets inherit their parent heading's depth and add their own indent (each two spaces / tab = one extra level). Optional `depth=N` fence attribute (e.g. ` ```markmap depth=2 `) prunes nodes deeper than N -- use a small depth for executive summaries, omit (or use a higher value) for detailed maps. The Mermaid renderer is reused, so `mmdc` is now required for both `mermaid` and `markmap` blocks (still optional, with a plain code-listing fallback if `mmdc` is missing).
- **`md2pdf` lazy-list normalization:** New pre-processor inserts a blank line before a list that follows a paragraph without one, matching GitHub Flavored Markdown / Obsidian behavior. Python-markdown is strict CommonMark and requires the blank line; authors used to GFM/Obsidian style routinely hit this and got bullet items rendered as inline paragraph text. Fix is idempotent (already-separated lists unchanged) and skips fenced code blocks so bullets inside `pre`/`code` are preserved as-is. Applies to both `-`/`*` bullets and numbered lists.

### Changed
- **`md2pdf` mermaid/markmap fence regex hardened:** Anchored to start-of-line so inline backticks in prose (e.g. ` ```markmap` ` mentioned in a sentence) no longer trigger block extraction.
- **`md2pdf` SKILL.md:** Documents the new mindmap support, `depth=N` attribute, lazy-list normalization step, and adds explicit install commands (`pip install weasyprint markdown` + `npm install -g @mermaid-js/mermaid-cli`) under Dependencies with a note that `mmdc` is required when using `mermaid` or `markmap` blocks.

## [1.16.3] - 2026-05-06

### Added
- **`outbox` skill (`/outbox`):** Lifecycle management for outgoing material in `<vault>/_outbox/`. Subcommands: `list` (default, scans `_outbox/*` and classifies items as PENDING / RESOLUTION-READY / DRAFT / WITHOUT MANIFEST based on `_manifest.md` state), `archive <folder>` (moves a resolved outbox folder into the relevant `_contacts/<contact>/YYMMDD-<theme>/` -- stripping the contact-name prefix that becomes redundant inside the contact's own folder, updating manifest `Status:` to `arkiverad`, appending `## Tidslinje`, adding a CHANGELOG entry, rewriting `source:` paths in `_tasks.yaml`, and searching the vault for stray references to the old path), `status` (alias for `list`), `help`. Closes the lifecycle gap where outbox material was sent and replied to but never returned to the contact's own folder -- the search target six months later is the contact folder, not a central archive. Multi-contact fan-out (ambassador-style) is detected and asks the user for resolution strategy (duplicate to each, or keep central). Never auto-completes tasks -- archiving is a file operation, not a workflow decision. Manifest schema clarified: an item is "resolution-ready" when `Status: skickad ...` AND all `Svar förväntas på` items are checked AND `Utfall` is populated. Registered in `ecosystem.yaml` skills registry under `user_invocable` with `Utility` badge.

## [1.16.2] - 2026-05-04

### Changed
- **`/ops prepare` dual-mode clarified to two-layer model.** Earlier framing in 1.16.1 implied the facilitator file was a superset (full prep + extras) and the agenda file was a stripped-down subset. Operational use surfaced that this inverts the natural workflow: the team-facing document should be the full standup-style prep (status overview, blockers, action items, agenda) -- exactly what prior single-mode prep files in the same folder look like -- and the facilitator file is a *separate* private add-on layer that contains only the additional content that would change behaviour or expose sensitive context if shared. The agenda is now the primary prep; the facilitator file is the extra. Updated: `skills/ops/SKILL.md` -- Preparation modes section rewritten with explicit "agenda file contains" / "facilitator file contains" lists and a "if it fits both, keep in agenda" rule; Step P5 reordered so agenda is generated first by mirroring prior-day single-mode prep, then the facilitator layer is derived; cross-reference rule restated (facilitator → agenda only, never the other direction). No config or filename changes -- this is a documentation/behaviour clarification only.

## [1.16.1] - 2026-05-04

### Added
- **`/ops prepare` dual-mode for group meetings:** New `meeting_types[<type>].preparation_mode` config in `_ops.yaml` (top-level, sibling to `workflows`). Values: `single` (default, one `preparation`/`förberedelse` file) or `dual` (two files: `YYMMDD-facilitator-*.md` private + `YYMMDD-agenda-*.md` shareable). Use `dual` for group meetings where the facilitator needs private notes (deflection strategies, time-boxing, sensitive probes, policy reminders) that must NOT appear in the document shared with attendees. The agenda file does not advertise that a facilitator file exists. Updates: `skills/ops/SKILL.md` (Step P5 filename resolution, Step P6 lifecycle, supersede step accepts all four filename patterns), `skills/ops-config/schema.md` (new top-level `meeting_types` section). Single-mode default preserved -- only meeting types explicitly listed with `preparation_mode: dual` get the new behaviour. NOTE: dual-mode filenames are English-only for now (`facilitator`, `agenda`); Swedish localisation deferred.
- **Marvin filename pattern recognition for dual-mode (paired with above):** `parsers/activity.py` `TYPE_KEYWORDS` adds `facilitator` and `agenda` -> `preparation` bucket. `static/js/dashboard.js` and `static/js/documents.js` recognise dual-mode files in thread keying, participant extraction, and prep-dot rendering. Marvin must ship together with this core-skills release.

## [1.16.0] - 2026-04-29

### Added
- **`vault_conventions` block in `ecosystem.yaml` (CR-010):** Authoritative declaration of every file the suite produces or consumes in a user's vault. Each entry documents path pattern, purpose, schema link (when one exists), writers, readers, and lifecycle. Three sections: `vault_root` (7 entries -- `_inbox/`, `_inbox/.audio/`, `_outbox/`, `_config/`, `_analytics/`, `_tasks.yaml`, `_Dashboard.md`), `per_folder` (6 entries -- `_ops.yaml`, `_tasks.yaml`, `_insights.yaml`, `_meta.yaml`, `_summary.yaml`, `CHANGELOG.md`), and `rules` (5 cross-cutting rules covering vault root resolution, inbox/outbox singularity, config resolution order, naming conventions, audio/transcript pairing). Bumps `contract_version` 1 -> 2; additive change, contract_version=1 clients ignore the new block. Marvin, Trillian (vault-pulse), and future external skills should read this as the contract.
- **Formal `_inbox/` schema at `docs/schemas/inbox.md` (CR-012):** Canonical contract for `_inbox/<id>.md` frontmatter (id, created, classification, status, source, target_skill, target_folder), `_inbox/.audio/<id>.m4a` pairing-by-basename rule, and lifecycle states (`pending` -> `processing` -> `processed` -> archived). Identifier format upgraded to `YYMMDD-HHMMSS[-slug]` for second-level uniqueness across multiple producers (Trillian writes audio, Deep Thought writes transcript later). `_inbox.yaml` is now a derived index, rebuilt from frontmatter; frontmatter wins on disagreement. Schema bump for `_inbox.yaml`: v1 -> v2 (auto-rewritten lazily on first `/inbox` run). Hidden `.audio/` subfolder convention keeps audio out of Obsidian sync by default. Producers: `/inbox`, Trillian, Deep Thought, Marvin web UI. Cross-linked from `vault_conventions` block.
- **Vault health check in `/ops status`:** New step that surfaces drift from the `vault_conventions` contract -- stray nested `_inbox/` or `_outbox/` folders (violates `rules.single_inbox_outbox`), unparseable `_ops.yaml` files, ops-aligned folders missing their `_ops.yaml`, and residual legacy `*-ops-config` skill installs (CR-011 deprecation). Silent when clean (one-line `Vault health: OK`); expands into a numbered warning list otherwise. Implements the runtime side of the CR-010 contract -- the rule was already in `ecosystem.yaml`, this surfaces violations.

### Changed
- **`/ops` config resolution chain rewritten (CR-011):** Org configs now live in the vault folder they describe (`<vault>/<org>/_ops.yaml`) instead of dedicated skill repos. New chain: (1) project-level `.claude/ops-config.yaml`, (2) folder-local `_ops.yaml` walked up from CWD until vault root, (3) vault-wide `<vault>/_config/base.yaml`, (4) skill `base.yaml`. Vault root is detected by `_inbox/`, `_outbox/`, or `.obsidian/` markers, or `VAULT_ROOT` env override. Updated in `skills/ops/SKILL.md`, `skills/ops-base/SKILL.md`, `skills/ops-config/README.md`. Replaces the pre-v1.16.0 step "Org config skill: `~/.claude/skills/{org}-ops-config/{org}.yaml`".

### Deprecated
- **`*-ops-config` skill-based discovery (CR-011):** `~/.claude/skills/acme-ops-config/`, `bravo-ops-config/`, `delta-ops-config/` are deprecated. They remain as fallback (between vault-wide and skill defaults) with a one-time per-session deprecation warning. Removed entirely in v1.17.0.

### Migration
- **CR-011 -- migrate org configs to vault folders.** One-time per machine:
  1. `cp ~/repos/acme-skills/skills/acme-ops-config/acme.yaml <vault>/acme/_ops.yaml`
  2. `cp ~/repos/bravo-skills/skills/bravo-ops-config/bravo.yaml <vault>/bravo/_ops.yaml`
  3. `cp ~/.claude/skills/delta-ops-config/delta.yaml <vault>/delta/_ops.yaml`
  4. Verify each new file parses: `python3 -c "import yaml; yaml.safe_load(open('<vault>/acme/_ops.yaml'))"`
  5. `cd <vault>/acme && /ops status` -- confirm team, language, terminology match the originals
  6. Repeat step 5 in `<vault>/bravo/` and `<vault>/delta/`
  7. **Do not** delete the old `*-ops-config` skill files yet -- they still work as fallback until v1.17.0
  
  After migration, new orgs (e.g. `delta`, `echo`) get a config by dropping a `_ops.yaml` in their vault folder -- no skill repo, no symlink, no SKILL.md.

## [1.15.10] - 2026-04-16

### Fixed
- **`md2pdf` orphaned headings fix:** Headings (h2/h3/h4) no longer appear alone at the bottom of pages. New `wrap_heading_sections()` function wraps each heading + its following content (up to ~3000 chars) in a `<section class="heading-group">` with `break-inside: avoid`. CSS updated with `break-after: avoid`, adjacent sibling rules, and heading-group container styling. Weasyprint's limited support for `page-break-after: avoid` is now worked around at the HTML level.

## [1.15.9] - 2026-04-15

### Added
- **`ecosystem.yaml` shared contract:** Machine-readable single source of truth for type enums, skill metadata, schema versions, and contact classification. Referenced by core-skills-visualisation and landing page to prevent drift. Includes: insight types (content + evolution), contact classification levels, skills registry with badges and subcommands, output artifacts, visualisation feature list.
- **`scripts/check-ecosystem-alignment.sh`:** Version alignment checker that reads ecosystem.yaml and verifies visualiser CLAUDE.md and landing page i18n reference the same core-skills version. Run after version bumps to detect drift.

## [1.15.8] - 2026-04-15

### Added
- **Contact classification taxonomy (CR-009):** New `classification` field in `_meta.yaml` with four levels: `family`, `personal`, `professional` (default), `confidential`. New `private` convenience boolean for backward compatibility with `_tasks.yaml` filtering. Folder naming convention documented (`a1-*`/`a2*` = family). Privacy defaults in `base.yaml` auto-classify contacts by folder name pattern when `_meta.yaml` is absent.
- **`analytics` privacy filtering updated (CR-009):** `/analytics contacts` excludes `family` and `personal` contacts. Classification resolved from: `_meta.yaml` field > `private` field > folder name pattern > `professional` default.
- **`daily-dashboard` contact-level filtering (CR-009):** Generic mode shows all classifications. Org/shared mode excludes `family`, `personal`, and `confidential` contacts. Task-level `private` field continues to work independently.
- **`insights` classification awareness (CR-009):** Insights still extracted from all contacts regardless of classification. Visualisation app responsible for filtering. Privacy scrubbing rules unchanged.
- **`ops-config` schema v1.3 (CR-009):** New `privacy_defaults` config block in `base.yaml`. Contact-meta-schema bumped to v1.1 with `classification` and `private` fields.

## [1.15.7] - 2026-04-15

### Added
- **`analytics` skill:** Vault-level content analytics -- file creation trends, skill adoption, contact engagement, content distribution, and unprocessed backlog detection. Analyses file metadata (names, dates, paths), not file contents. Outputs dated snapshots to `_analytics/` folder in vault root with automatic archiving of older snapshots. Subcommands: `overview` (vault-wide metrics, growth trajectory, distributions), `skills` (per-skill adoption over time, structured vs unstructured ratio), `contacts` (engagement timelines, network growth, lifecycle patterns), `backlog` (unprocessed .txt files, missing _insights.yaml, stale inbox items), `help`. Uses path-first classification to avoid keyword miscount (~17% improvement over pure keyword matching). Privacy-aware via `_meta.yaml` `classification` field. Standalone skill -- no dependency on ops-base or ops-config.

## [1.15.6] - 2026-04-15

### Added
- **`md2pdf --outbox NAME` mode:** One-command outbox packaging. Creates `<vault>/_outbox/YYMMDD-NAME/`, PDFs every input markdown into that folder (or one combined PDF if `--combined` is also given), and generates a `_manifest.md` skeleton (status/kanal/kontakt/projekt + Innehåll table) plus a `YYMMDD-NAME-mejl.txt` email stub with subject + Bilagor listed and body left empty. NAME follows the contact convention (`förnamn-efternamn_organisation`). Vault root is auto-detected by walking up from cwd for `_outbox/` or `_contacts/` markers, with `$OBSIDIAN_VAULT` fallback and `--vault PATH` override. Optional `--subject TEXT` pre-fills the email Ämne line. Warns (non-fatal) if `_contacts/<NAME>/` is missing in the vault. Replaces the manual 4-step process of dated-folder creation, per-file PDF runs, hand-written manifest, and hand-written email stub.

### Added
- **`md2pdf` skill:** Markdown-to-PDF converter using weasyprint. Professional A4 styling with page numbers, tables, typography. Mermaid diagrams rendered as high-res PNG (SVG foreignObject not supported by weasyprint). Supports individual files, combined output, and custom CSS. Dependencies: weasyprint, markdown (Python), mmdc (npm, optional).

## [1.15.4] - 2026-04-07

### Added
- **`ops-config` swedish_chars sub-tree inheritance (CR-007):** New `language_inheritance` config block in `base.yaml`. By default, files written under `_projects/**`, `_contacts/**`, `_private/**`, or `_inbox/**` automatically inherit `swedish_chars: strict` from base regardless of whether the folder has its own CLAUDE.md. Catches sub-trees like `_projects/<client>/` that previously slipped through enforcement and accumulated character drift. Override per folder via CLAUDE.md.
- **`ops-config` swedish_substitutions.yaml:** New data file with the seed substitution list (verbs, prepositions, nouns, adjectives) loaded from MEMORY.md. Single source of truth for both `/ops normalize` and the `/insights` pre-write validator. Each entry has `from`, `to`, `category`, optional `ambiguous` flag for cases like `ar`/`är` and `bor`/`bör` where the ASCII form could be a different word.
- **`ops` `/ops normalize` subcommand (CR-007):** Lint pass that scans markdown and YAML files for known Swedish character drift and restores correct characters. Supports single files or recursive folder scans. Flags: `--dry-run` (preview diff), `--strict-no-ambiguous` (skip ambiguous substitutions). Skips code blocks, inline code, URLs, file paths, YAML keys, and lines marked `<!-- no-normalize -->`. Updates folder CHANGELOG.md when applying.
- **`insights` pre-write Swedish character validator (CR-007):** Before writing any `_insights.yaml` entry with Swedish text in `summary`/`rationale`/`context`, scan against the substitution map. Refuses to write on non-ambiguous violations; warns on ambiguous ones. The structural validation that the MEMORY.md reminder cannot provide.
- **`ops-base` Step 7 swedish_chars resolution order documented:** New explicit 4-step resolution rule (folder CLAUDE.md → venture config → inheritance glob → base default). Points to `swedish_substitutions.yaml` as the canonical substitution list and to `/ops normalize` for after-the-fact remediation.
- **`ops-config` schema v1.2:** Bumped from v1.1 to reflect addition of `language_inheritance` config block and the substitution data file.

## [1.15.3] - 2026-04-07

### Changed
- **`transcript` Structure rule reordered (CR-006):** New canonical section order is **Nästa steg → Beslut → Konklusion → Diskussion → Bakgrund**. Action items first (a reader scanning at 08:30 needs what they own first, not narrative). Konklusion is the wrap-up of the actions/decisions above, not a discussion summary. Bakgrund moves to the bottom (reference, not navigation).
- **`transcript` Beslut/Decisions section is now mandatory.** Always include the section, even if there were no formal decisions -- in that case write `*(Inga formella beslut -- diskussionen var orienterande.)*` or the English equivalent. Honest absence is searchable; silent omission is not.
- **`transcript` Action Item Table format standardised:** Required 5-column markdown table format with `#`, `Åtgärd/Action`, `Ägare/Owner`, `Prio/Priority`, `Deadline`. If owner or deadline is unknown, write `?` rather than omitting the column. The visualisation app and `/daily-dashboard` parse this table -- variants break them.
- **`transcript` canonical heading names locked.** Pick one Swedish + one English term per concept: Nästa steg/Next Steps, Beslut/Decisions, Konklusion/Outcome, Diskussion/Discussion, Bakgrund/Background, Blockers. Banished variants (will not be produced in new files): Sammanfattning, Executive Summary, Summary, Action Items, Åtgärdspunkter, Huvudpunkter, Key Discussion Points, Decisions Made.
- **`transcript` Konklusion length floor removed.** A short meeting can still have a 1-sentence outcome. Always include the section, however brief. The undocumented ~110-word floor is removed.
- **`ops-base` canonical heading order documented** with the same rules as `/transcript`. Applies to both Concise and Detailed Strategic two-tier summary formats.
- **`daily-dashboard` meeting status detection** now recognises canonical headings (Nästa steg, Beslut, Konklusion, Diskussion + English equivalents). Legacy headings (Sammanfattning, Executive Summary, Action Items, etc.) are kept in the detection list for read-only back-compat with pre-CR-006 files.

### Added
- **`transcript` Template variants by meeting length (CR-006):** Three modes -- Concise (<30 min), Standard (30-90 min, default), Extended (>90 min). Skill picks variant by estimating duration from transcript metadata. Override with `/transcript --concise` or `/transcript --extended`.
- **`ops-config` base.yaml strings:** New canonical heading keys under `transcript`: `decisions`, `outcome`, `discussion`, `background`, `blockers`, `no_decisions_marker`, `action_table_headers`. Both English and Swedish defaults.

### Migration
- **Existing files keep their headings.** This change applies to new files only. The daily-dashboard's section detection retains the legacy heading variants for back-compat reads. No bulk migration is performed.

## [1.15.2] - 2026-04-07

### Changed
- **`preparation` agenda-card-first format (CR-005):** Restructured prep document template around a 60-second walk-in card on top (agenda + open actions), with deep-dive content below the fold separated by a horizontal rule. Top-of-file is now self-sufficient -- a reader who only sees the walk-in card can lead the meeting.
- **`preparation` Agenda Tag System (CR-005):** Each agenda item must start with one of five tags: `[DECISION]`, `[DEMO]`, `[STATUS]`, `[QUESTION]`, `[FYI]` (Swedish: BESLUT/DEMO/STATUS/FRÅGA/FYI). Item text after the tag must be a question or deliverable, not a topic noun phrase. Tags resolve from `strings.agenda_tags` in org config.
- **`preparation` Step 2.5 cross-reference scan is now mandatory** with explained relevance. Each cross-reference link must include a one-sentence explanation of why it matters; bare links are forbidden. Skip the section entirely if no relevant lateral mentions found.
- **`preparation` walk-in card prioritisation rule:** Maximum 5 items in the walk-in card -- they must be the most critical, not the first 5 reported. Items 6+ go in an "Övriga punkter" section after the deep dives.
- **`preparation` single-document principle:** A prep file may not reference another prep file as required reading. If two prep streams converge, merge them.
- **`preparation` Background section moved to bottom** of the document. It is reference material, not navigation.

### Added
- **`preparation` Step 0 frozen-prep check (CR-005):** Before writing or modifying a prep file, refuse if the meeting date is in the past (with `--force` override). Prevents mid-meeting contamination of prep files. Live updates belong in the transcript file, not the prep file.
- **`ops` bidirectional supersede linkage (CR-005):** When `/ops` marks a prep file as superseded, it now also writes a `*Preparation: [filename](path)*` back-link into the meeting summary's metadata footer. Readers can navigate prep -> transcript or transcript -> prep.
- **`ops-config` base.yaml strings:** New keys `preparation.cross_references`, `preparation.their_actions`, `preparation.deep_dive_separator`, and the `agenda_tags` table (English + Swedish defaults).

## [1.15.1] - 2026-04-06

### Changed
- **`ops` prepare filename:** Include organization/project name in preparation filenames (`YYMMDD-preparation-[org/project]-[type].md`) to distinguish preparations created the same day for different orgs/projects. H1 heading also includes org/project prefix.

## [1.15.0] - 2026-04-04

### Added
- **Skill evolution loop (CR-004):** Three-step feedback loop — capture, compile, improve. Skills silently log execution feedback (`edge_case`, `correction`) to `_insights.yaml`. New `/insights compile` finds patterns. New `/insights propose` generates SKILL.md improvement diffs. Configurable `auto_apply` for fully automatic evolution. Inspired by Bosma's Promptware and Karpathy's LLM Knowledge Base patterns.
- **`ops-base` Step 9:** Execution feedback capture — silently logs edge cases and user corrections to `_insights.yaml` when `evolution.enabled` is true. Inherited by all ops-based skills.
- **`transcript` Step 4.5:** Execution feedback capture — same as ops-base Step 9, for standalone transcript processing.
- **`insights` subcommands:** `compile`, `compile since YYMMDD`, `propose`, `propose apply [file|all]`.
- **`ops-config` schema:** New `evolution` section under `workflows.knowledge_extraction` with `enabled`, `auto_apply`, `compile_threshold`, `propose_threshold`.
- **`ops-config` base.yaml:** New insight types `edge_case`, `correction`, `skill_pattern` added to default types list. Evolution config defaults added.
- **`docs/proposals/`:** Directory for skill improvement proposals generated by `/insights propose`.
- **`ops-config` schema v1.1:** Bumped from v1.0 to reflect addition of `evolution` config section and execution feedback types.

## [1.14.1] - 2026-04-04

### Changed
- **CR index:** Renumbered self-evolution loop CR-001→CR-004 for chronological consistency. Registered CR-003 (inbox) as implemented.

## [1.14.0] - 2026-03-24

### Added
- **`ops` Verticals support (Step 9.5):** After meeting processing, /ops now checks for configured vertical documents -- living documents that aggregate insights across multiple meetings on a single strategic topic. When topic keywords from the meeting match a vertical's trigger, the user is prompted to update it. Verticals are config-driven via `workflows.verticals` in org config.
- **`ops-config` schema:** Added `verticals` section under `workflows` with fields: `path`, `name`, `topics`, `trigger` (if_mentioned/always).

## [1.13.2] - 2026-03-15

### Changed
- **`transcript` Structure rule:** Added "Conclusion first, details second" requirement. Summaries must now lead with the actual outcome/decision, followed by next steps, then background sections (labeled with "Bakgrund:" prefix). Anti-pattern guidance added to avoid "Sammanfattning" that describes discussion rather than conclusion.
- **`transcript` Name Resolution:** Added explicit rule to never trust transcript spellings. Names must be resolved against filename, `_meta.yaml`, and org config before use throughout summary content.

## [1.13.1] - 2026-03-12

### Added
- **`ops` ATTACHMENTS AND MEDIA section:** Guidance for handling PDFs, presentations, and binary files referenced in meetings. Includes detection triggers, placement convention (`.attachments/`), naming format (`YYMMDD-description.ext`), linking format for meeting summaries, and workflow steps for asking user and suggesting moves.

## [1.13.0] - 2026-03-08

### Added
- **`inbox` skill:** Universal entry point for unstructured content (voice memos, quick notes, emails, raw text). Auto-classifies and routes to the appropriate downstream skill (`/transcript`, `/ops`, `/tasks`). Subcommands: `/inbox [content]`, `/inbox status`, `/inbox process [id]`, `/inbox help`. Stores items in `_inbox/` with `_inbox.yaml` index. Supports web UI via core-skills-visualisation.
- **README.md:** Added inbox skill to skill table, dependency tree, overview table, and choosing guide.

## [1.12.1] - 2026-03-04

### Fixed
- **`tasks/skill.md` anonymization:** Replaced real company names, personal names, and project identifiers with generic placeholders in all examples and documentation

## [1.12.0] - 2026-03-04

### Changed
- **Distributed `_tasks.yaml` system (v2):** Tasks are now tracked in per-folder `_tasks.yaml` files (like `_insights.yaml`) instead of a single central file. Replaces `task-priority-matrix.md` entirely.
  - `tasks/skill.md`: Rewritten for v2 schema -- per-folder discovery, `--all` aggregation, `context`/`scope` fields, local file creation
  - `ops/SKILL.md`: Step 5 `task_yaml` replaces `task_matrix`; Step 9 task import targets local `_tasks.yaml`; fallback creates v2 file
  - `daily-dashboard/SKILL.md`: Multi-file scanning for tasks; groups by context; updated org mode task discovery and priority tracker links
  - `transcript/SKILL.md`: Step 4 task import targets local folder `_tasks.yaml` (not vault root); creates v2 file if missing
  - `ops-base/SKILL.md`: Task management section updated for per-folder `_tasks.yaml` convention

## [1.11.2] - 2026-03-04

### Changed
- **Vault folder structure redesign:** Updated all skills to use new `_contacts/`, `_projects/`, `_private/` convention instead of `=*/` prefix pattern
  - `transcript/SKILL.md`: Contact folder discovery now checks `_contacts/` directory
  - `preparation/SKILL.md`: Folder matching uses `_contacts/firstname-lastname/` format
  - `daily-dashboard/SKILL.md`: Scan locations, contact name extraction (hyphen-separated), symlink paths updated
  - `insights/SKILL.md`: Scan paths and examples use `_contacts/` and `_projects/` prefixes
  - `tasks/skill.md`: Example vault path updated from `=privat/` to `_private/`
  - All skill README.md files updated to match
- `README.md`: Version to 1.11.2

## [1.11.1] - 2026-03-04

### Changed
- **Privacy enforcement in `_insights.yaml`:** Added explicit rules to `transcript` Step 3.5, `insights` Extraction Reference, and `ops` Step 5.5 -- NEVER include personal names or company names in `summary`, `rationale`, or `tags` fields. Includes bad/good examples.
- **Swedish character enforcement strengthened:** Added YAML-specific reminders to `transcript`, `insights`, and `ops` skills -- `_insights.yaml` fields are equally prone to missing å, ä, ö as markdown files.
- Anonymized bad-example snippets in `transcript` and `insights` skills (replaced real names with generic placeholders)
- `transcript/SKILL.md`: Removed specific user name reference from Step 4 task import description
- `README.md`: Version to 1.11.1

## [1.11.0] - 2026-03-04

### Added
- **`insights` skill:** Knowledge extraction manager for retroactive insight extraction
  - `reprocess [target]`: Extract insights from existing YYMMDD-*.md transcript files
    - Target: folder path, `all` (all CHANGELOG.md folders), `since YYMMDD` (date filter)
    - Same extraction logic as transcript Step 3.5 (types, threshold, dedup)
    - Progress reporting per folder, summary at end
  - `scan-claude-md`: Extract embedded knowledge from CLAUDE.md files in vault
    - Type mapping: decisions, preferences, learnings, patterns from structured sections
    - Re-extracts when CLAUDE.md is modified after last extraction
  - `status`: Show insights statistics (counts, top folders, reprocessing opportunities)
  - `help`: Usage guide with examples

### Changed
- `README.md`: Added insights skill to skills table, dependency diagram, comparison, workflows, interaction diagram, version to 1.11.0

## [1.10.0] - 2026-03-03

### Added
- **Knowledge Extraction (`_insights.yaml`):** Silent accumulation layer that captures durable insights from meetings and conversations
  - `transcript` Step 3.5: Scans summaries for decisions, preferences, learnings, opportunities, and patterns
  - `ops` Step 5.5: Same extraction with additional ops-specific sources (domain additions, agenda resolutions)
  - Per-folder `_insights.yaml` files alongside CHANGELOG.md
  - Deduplication by source file, configurable threshold, max 10 insights per meeting
  - Never surfaces in skill output -- visualization app is the only consumer
- **`ops-config` base.yaml:** `knowledge_extraction` workflow config (enabled by default)
- **`ops-config` base.yaml:** `strings.insights` and `strings_sv.insights` i18n blocks

## [1.9.0] - 2026-03-03

### Added
- `preparation`: Step 2.5 -- Cross-Context Scan. After gathering context from the contact's folder, scans recent `YYMMDD-*.md` files across all `=*/` folders (last 7 days) for mentions of the contact, company, or key topics. Adds a `{strings.preparation.cross_references}` section to the preparation document when relevant mentions are found. Skips when fewer than 3 contact folders or no matches.
- `README.md`: Daily Workflow Guide section -- consolidated overview of which skills to run before, during, and after meetings throughout a workday

## [1.8.3] - 2026-02-26

### Added
- **`ops` subcommand: `/ops help`** -- shows usage guide, skill correlation, config loading, and common patterns

### Changed
- Anonymized all documentation: replaced company names, personal names, infrastructure details, and GitHub URLs with generic placeholders
- `ops/SKILL.md`: Added `help` subcommand definition, argument-hint updated
- `README.md`: Updated /ops description, workflow comparison, skill selection table, version to 1.8.3
- `README.md`: Rewrote skill selection guide, added quick-start table, updated interaction/lifecycle diagrams to show /ops as primary path

## [1.8.2] - 2026-02-26

### Added
- **`ops` subcommand: `/ops status`** -- shows available org configs, active config for current directory, team, workflows, and base defaults
- **`ops` Step 9: Post-Processing** -- optional task import and dashboard refresh after meeting processing
  - `post_processing.task_import`: Extract action items from summary, match/import to `_tasks.yaml`
  - `post_processing.dashboard_refresh`: Regenerate org dashboard after all updates
- **`ops` usage guidance:** "WHEN TO USE /OPS vs /TRANSCRIPT" section in SKILL.md
- **`ops-config` schema:** `post_processing` section (task_import + dashboard_refresh)
- **`ops-config` base.yaml:** `post_processing` defaults (both disabled)

### Changed
- `ops/SKILL.md`: Added SUBCOMMANDS section (`/ops status`), argument-hint updated, added `post_processing` to config table, added Step 9, added usage guidance
- `ops-config/README.md`: Updated to reference `/ops` instead of removed domain skills
- `README.md`: Updated /ops description with status subcommand, workflow comparison, skill selection table, task flow diagram, config list, version to 1.8.2

## [1.8.1] - 2026-02-25

### Removed
- `engagement-ops` skill (moved to [bravo-skills](https://github.com/bravo-org/bravo-skills) -- consulting-specific, not core)

## [1.8.0] - 2026-02-25

### Added
- **`ops` skill:** Unified meeting and operations processing, config-driven for any organization
  - Replaces `project-ops` (core-skills), `bravo-ops` (bravo-skills), `management-ops` and `marketing-ops` (acme-skills)
  - Summary format driven by `summary_sections` config or TWO-TIER default
  - Configurable file updates (1-5 files), action propagation, agenda management
  - Domain additions applied from org config
  - Fallback to base.yaml when no org config exists
- **`ops-config` schema additions:**
  - `summary_sections`: Custom meeting summary structure (table/subsections/freeform)
  - `status_terminology`: Domain-specific work and resolution status terms
  - `issue_id_format`: Structured issue ID pattern
  - `workflows.agenda_management`: Post-meeting agenda updates (enabled, file, section)
- **`ops-config` base.yaml defaults:** Empty summary_sections, empty status_terminology, null issue_id_format, agenda_management disabled

### Removed
- `project-ops` skill (replaced by `/ops` with project-level config)

### Changed
- `ops-base`: Updated description and references to point to `/ops` instead of domain-specific skills
- `README.md`: Updated skills table, dependency diagram, comparison section, workflow diagrams for `/ops`

## [1.7.5] - 2026-02-24

### Removed
- `cr` skill (moved to [bravo-skills](https://github.com/bravo-org/bravo-skills))

## [1.7.4] - 2026-02-23

### Changed
- **`transcript` Step 3:** CHANGELOG update is now mandatory -- always creates or updates CHANGELOG.md in target folder. If no CHANGELOG exists, one is created automatically with entries for all existing files in the folder.

## [1.7.3] - 2026-02-21

### Added
- **`tasks` skill:** New personal task tracker with cross-project correlation
  - Central `_tasks.yaml` index at vault parent level
  - Source linking back to meetings/decisions
  - Automatic carry-forward of incomplete tasks
  - Privacy model (`private: true/false`) for shared vs personal tasks
  - Project tagging for cross-project views
  - Structured YAML format with history tracking
  - Commands: `show`, `add`, `done`, `import`, `weekly`, `archive`, `migrate`
- **`transcript` Step 4:** Task import integration
  - Offers to import action items to `_tasks.yaml` after saving transcript
  - Auto-detects project from file path
  - Links tasks back to source meeting
  - Respects existing task schema
- **`daily-dashboard` task integration:**
  - Reads active tasks from `_tasks.yaml`
  - Displays in "Teamfokus" section grouped by priority
  - Shows overdue, P0, P1, P2 with source links
  - Includes completed tasks from `_tasks-history.md`
  - Task counts in Quick Stats table

### Changed
- `README.md`: Added comprehensive skill interaction documentation with state diagrams
- `transcript/skill.md`: Added Step 4 (Task Import), updated meeting lifecycle diagram
- `daily-dashboard/skill.md`: Added Personal Task Integration section, updated templates and execution steps

### Architecture
- Tasks flow: `/transcript` extracts action items -> offers import -> `_tasks.yaml` -> `/daily-dashboard` displays
- Central task index enables cross-project visibility while respecting per-project filtering
- Privacy model separates personal tasks from shared team views

### Notes
- **Person+project folder pattern validated:** Merged contact+project folders using the pattern `=person-project/`. Transcript skill routes via CLAUDE.md routing table. No skill code changes required.

## [1.7.2] - 2026-02-19

### Changed
- `daily-dashboard`: Org mode now writes to `_Dashboard-{org}.md` (e.g. `_Dashboard-acme.md`) instead of `_Dashboard.md`. Generic mode keeps `_Dashboard.md`. Both coexist without collision.

## [1.7.1] - 2026-02-19

### Fixed
- `update-skills`: All git commands now use `git -C <repo-path>` instead of relying on shell working directory. Prevents operating on the wrong repository when processing multiple repos sequentially.
- `update-skills`: Added safety rule 9 -- explicit `-C` flag requirement for every git command

## [1.7.0] - 2026-02-19

### Added
- **String tables (i18n):** `ops-config` schema and `base.yaml` now include `strings` (English) and `strings_sv` (Swedish) blocks for configurable section headers, annotations, labels, and filename keywords
- **Lifecycle integration:** `/transcript` Step 1.5 links back to preparation files when one exists for the same contact + date
- **Standup discovery:** `/daily-dashboard` now categorizes `standup`/`daily-standup` files in a dedicated "Standup/Projekt" section
- **Dashboard deduplication:** When both preparation and transcript exist for same contact + date, only the transcript is shown (preparation suppressed)
- **README howto:** "How Skills Work Together" section documenting meeting lifecycle, file discovery, config-driven strings, and CHANGELOG conventions

### Changed
- `ops-config/schema.md`: Added `strings` section definition with resolution order documentation
- `ops-config/base.yaml`: Added `strings` and `strings_sv` default blocks
- `preparation/SKILL.md`: Template annotated with `{strings.*}` references, string resolution section added
- `transcript/SKILL.md`: String resolution section, Step 1.5 lifecycle link, metadata footer, lifecycle diagram
- `daily-dashboard/SKILL.md`: String resolution section, expanded 3-category file classification, deduplication logic, standup scanning in org mode
- `README.md`: Added "How Skills Work Together" section, version bump to 1.7.0

### Notes
- `bravo-ops` uses `YYYY-MM-DD` date format instead of `YYMMDD` -- not addressed in this release but noted for future alignment
- All changes are backwards-compatible: skills without config loaded fall back to current hardcoded strings

## [1.6.4] - 2026-02-19

### Added
- `preparation` skill for creating structured meeting preparation documents
  - Takes a contact name + optional date: `/preparation david tomorrow`
  - Reads previous transcripts, preparations, and CHANGELOG from the contact's `=*/` folder
  - Generates briefing with context, numbered discussion topics, open action items, and suggested agenda
  - Supports post-meeting updates with `[UTFALL]` annotations
  - Output follows `YYMMDD-förberedelse-*.md` naming convention, auto-discovered by `/daily-dashboard`

### Changed
- `daily-dashboard`: Rewritten to support two modes -- generic and org
  - Generic mode (default): scans current working directory for `YYMMDD-*.md` files in `=contact/` folders
  - Org mode: pass an org name (e.g. `/daily-dashboard acme`) to load org config and use project-specific discovery
  - New argument format: `[org] [today|tomorrow|YYMMDD]`
  - New symlink types: `_PREP-*` for preparations, `_TODAY-*` for meetings
  - Persistent symlinks (`_MGMT-*`, `_MKT-*`, etc.) only created in org mode
  - Swedish-language dashboard in generic mode
- `transcript`: Added cross-reference to `/preparation` skill and naming convention documentation

## [1.6.3] - 2026-02-17

### Changed
- `daily-dashboard`: Added casing convention (title case for status labels, e.g. "Completed" not "COMPLETED")
- `daily-dashboard`: Added "Tomorrow" section to template with daily standup placeholder
- `daily-dashboard`: Added completed meeting example to template

## [1.6.2] - 2026-02-17

### Added
- `daily-dashboard` skill for daily meeting and task dashboard generation
  - Creates mobile-friendly `_Dashboard.md` with meeting links and embeds
  - Creates desktop symlinks for quick access (`_TODAY-*`, `_MGMT-*`, `_MKT-*`, `_MOBILE-*`)
  - Auto-discovers meetings by date (YYMMDD format)
  - Extracts critical items from priority matrices
  - Standalone skill, no dependency on ops-base

## [1.6.1] - 2026-02-15

### Changed
- Moved origin to `your-username/core-claude-skills` (public)
- Deleted old `bravo-org/core-skills` GitHub repo
- Updated all documentation URLs across core-skills, acme-skills, and bravo-skills

## [1.6.0] - 2026-02-15

### Removed
- `management-ops` skill (moved to [acme-skills](https://github.com/acme-org/acme-claude-skills))
- `marketing-ops` skill (moved to [acme-skills](https://github.com/acme-org/acme-claude-skills))
- `bravo-ops` skill (moved to [bravo-skills](https://github.com/bravo-org/bravo-skills))
- `ops-config/acme.yaml` (moved to acme-skills as `acme-ops-config`)
- `ops-config/bravo.yaml` (moved to bravo-skills as `bravo-ops-config`)

### Changed
- core-skills is now purely generic: ops-base, ops-config (schema + base only), transcript, project-ops, cr, update-skills
- Updated update-skills sources table with acme-skills and bravo-skills repos
- Updated README with new skill table, dependency diagram, and related repos
- Updated ops-base config docs to reflect org configs as separate skills
- Version bump to 1.6.0

## [1.5.0] - 2026-02-15

### Changed
- Renamed repository from `bravo-skills` to `core-skills` to reflect its role as the generic foundation
- Replaced all relative cross-skill paths (`../ops-base/`, `../ops-config/`) with skill-name references (`~/.claude/skills/`) that resolve through symlinks regardless of repo location
- Updated config resolution pattern: org configs now live in their own skill directories (`{org}-ops-config/{org}.yaml`) instead of `ops-config/{org}.yaml`
- Updated update-skills sources table with new repo name and URLs
- Updated all documentation (README.md, README-local-setup.md) with new repo name
- Version bump to 1.5.0

## [1.4.0] - 2026-02-15

### Added
- `update-skills` skill for skill repo management
  - 4 operations: update (default), status, check, install
  - Multi-remote support with version safety (commit graph ancestor check before pull)
  - Repo discovery via self-discovery, symlink scanning, and sources table matching
  - Automatic symlink creation for new skills after pull
  - Symlink health auditing (broken, missing, orphaned detection)
  - Repo installation with automatic remote configuration
  - Standalone: no dependency on ops-base or ops-config
- Bootstrapping shortcut in README: clone + single symlink + `/update-skills update`

### Changed
- Made repo paths flexible: removed hardcoded `~/Projects/` from sources table and all documentation
  - Repos are now discovered dynamically via symlink resolution (self-discovery + symlink scanning)
  - `install` clones repos as siblings of `core-skills` (base directory detected from `update-skills` symlink target)
  - Bootstrapping instructions now work from any directory
- Updated README.md with update-skills in skills table, comparison section, dependency diagram, and installation instructions
- Simplified README installation section: replaced 9-symlink manual setup with 4-line quick start using `/update-skills` bootstrapping
- Removed Remotes section from public README (internal detail)
- Added `README-local-setup.md` for NAS-first setup on local network machines (clone from NAS, dual-remote config)
- Version bump to 1.4.0

## [1.3.0] - 2026-02-15

### Added
- `cr` skill for change request lifecycle management
  - 10 operations: create, status, promote, branch, list, next, show, deps, version, audit
  - Draft/Proposed templates with status lifecycle enforcement (Draft -> Proposed -> Planned -> Implemented -> Archived)
  - CR index management with automatic README.md updates
  - Git branch creation for Proposed CRs (kebab-case branches, snake_case filenames)
  - Integrity auditing with auto-fix (orphaned files, broken links, status mismatches)
  - Project-agnostic: CR directory path configurable via CLAUDE.md

### Changed
- Updated README.md with cr skill in skills table, comparison section, dependency diagram, and installation instructions
- Version bump to 1.3.0

## [1.2.1] - 2026-02-12

### Added
- Comprehensive skill comparison section in README
  - Overview table (organization, language, files updated, domain focus)
  - Shared features via ops-base
  - Detailed differences between each skill
  - Workflow comparison diagrams
  - Skill selection guide
  - Instructions for adding new organizations

## [1.2.0] - 2026-02-12

### Added
- `ops-config` configuration system for organization-agnostic skills
  - `schema.md`: YAML schema definition for org configs
  - `base.yaml`: Default fallback configuration
  - `acme.yaml`: Acme organization (English, full team, responsibility matrix)
  - `bravo.yaml`: Bravo organization (Swedish, action propagation enabled)
- Structured extraction format in `transcript` skill
  - YAML-based extraction output for domain skills
  - Enables consistent parsing across all ops skills

### Changed
- `ops-base`: Added configuration resolution logic and workflow orchestration
- `management-ops`: Now reads team/terminology from acme.yaml config
- `marketing-ops`: Now reads team/terminology from acme.yaml config
- `bravo-ops`: Now reads team/terminology from bravo.yaml config
- Updated README.md with config system documentation and architecture diagram

### Architecture
- Skills are now organization-agnostic via layered config system
- Config resolution: project-level > org-level > base defaults
- Transcript serves as universal extraction layer for domain skills

## [1.1.0] - 2026-02-12

### Added
- `bravo-ops` skill for Bravo business operations
  - Swedish-language output for all documentation
  - Integrates with Bravo styrning/ templates (mall-motesreflektion.md)
  - Decision propagation to BRAVO.md, actions to ALEX.md/HANK.md
  - Customer sentiment tracking, delivery status monitoring
  - Extends ops-base framework

### Changed
- Updated README.md with bravo-ops in skills table and dependency diagram

## [1.0.1] - 2026-02-12

### Added
- `project-ops` skill for development standup processing
  - 5-file update workflow (summary, task-priority-matrix, README, CHANGELOG, meetings index)
  - 8-section detailed meeting format
  - Development-specific sections (Completed, In Progress, Technical Updates, Issues, Decisions, Actions, Version Status, Status Summary)
  - Extends ops-base framework

### Changed
- Updated README.md with project-ops in skills table and dependency diagram

## [1.0.0] - 2026-02-11

### Added
- Initial release with 4 skills:
  - `ops-base` - Shared operational framework
  - `transcript` - Transcription processing
  - `management-ops` - Executive management documentation
  - `marketing-ops` - Marketing operations documentation
