#!/usr/bin/env python3
"""What is in the inbox: the register, the ledger and the folder, reconciled.

The companion to `skills/outbox/resolved.py --survey`, and written for the same
reason (CR-134): every check that existed asked whether a single item was well
formed, and nothing asked what the whole population looked like or whether it had
moved. On one vault that let 215 of 253 register entries point at files that did
not exist -- 85 % drift -- while the register reported them as waiting to be
processed.

The inbox has one failure mode the outbox cannot have. An outbox manifest lives
*inside* its folder, so the record and the material cannot come apart. The inbox
register is a separate file from the content it describes, so it can drift
silently and did. Hence the three-way reconciliation here: entry, file, outcome.

Read-only, and prints to stdout: it writes no file. Which flags produce which
view (CR-138 -- the shape is contracted in `skills/inbox/SKILL.md`, not only here):

    (no flag)             JSON: the three-way reconciliation above
    --markdown            the same reconciliation as prose -- the situation half
    --table --markdown    the operator-facing task audit: every open entry, one
                          row each, a proposed bucket and an empty `Godta` column
    --undated --markdown  the working list of entries with neither date nor age
    --migration           the context -> venture worksheet, venture column first

Five views, and the flags are not exclusive: `main()` tests them in order, so
`--migration` wins over `--table`, which wins over `--undated`. `--table` and
`--undated` print JSON without `--markdown`; `--migration` never reads that flag
and prints the worksheet either way.

`--markdown` on its own is a situation report; it is `--table` that makes it the
audit the operator decides from. Every open entry appears there exactly once --
a subset under the audit's filename is a regression.

**Every ledger, not only the inbox's (CR-195).** `--table` also reads every local
`<folder>/_tasks.yaml` in the vault -- the contract's `walk_skip` list and every
dot-folder skipped, and a folder whose effective `workflows.task_ledger.mode` is
not `local` left out -- and their open entries join the same venture -> project
grouping with a `Källa` cell naming the ledger. A ledger whose `last_updated`
lags its folder's newest dated file by more than `--stale-days` gets one note
under its project heading. `--inbox-only` prints today's inbox-ledger view, and
a vault whose folder ledgers hold no open entry gets that same view. The other
views read the inbox ledger only, as before.
"""
import argparse
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

# docs/schemas/inbox.md. `new`, `archived`, `filed`, `keep` and `cancelled` are
# in live use and none of them is declared -- which is the point of listing the
# enum in code rather than in prose (CR-132).
DECLARED = ("pending", "processing", "processed", "skipped")

DATE = re.compile(r"^(\d{2})(\d{2})(\d{2})")


def as_date(v):
    m = DATE.match(str(v or ""))
    if not m:
        return None
    try:
        return date(2000 + int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def age(v, today):
    d = as_date(v)
    return None if d is None else (today - d).days


def is_open_task(task, status_mod):
    return status_mod.is_open(task) if status_mod else task.get("status") == "pending"


def movement(vault, today):
    """What closed today, so a living document shows it moving rather than only its size.

    Counted from `completed:` for finished entries and from a note carrying today's
    stamp for withdrawn ones -- the ledger has no closing date for the latter
    (CR-127 proposes one). Honest about that: a withdrawal without a dated note is
    not counted.
    """
    import yaml
    led = yaml.safe_load((vault / "_inbox" / "_tasks.yaml").read_text(encoding="utf-8"))
    stamp = today.strftime("%y%m%d")
    done = cancelled = 0
    for t in led.get("tasks", []):
        st = str(t.get("status") or "")
        if st == "completed" and str(t.get("completed") or "") == stamp:
            done += 1
        elif st == "cancelled" and any(stamp in str(n) for n in (t.get("notes") or [])):
            cancelled += 1
    return {"closed_today": done, "cancelled_today": cancelled}


def survey(vault: Path, today: date, stale_days: int = 30) -> dict:
    import yaml
    inbox = vault / "_inbox"
    reg = yaml.safe_load((inbox / "_inbox.yaml").read_text(encoding="utf-8"))
    items = reg.get("items", [])

    # --- the register, reconciled three ways -------------------------------
    def locate(i):
        f = str(i.get("file") or "")
        if not f:
            return None
        for base in (inbox, inbox / ".archive"):
            if (base / f).exists():
                return str(base.relative_to(vault))
        at = i.get("archived_to")
        if at and (vault / str(at).lstrip("./")).exists():
            return "archived_to"
        return None

    def has_outcome(i):
        p = i.get("processed") or {}
        return bool(i.get("output_file") or p.get("output_file") or i.get("archived_to"))

    entries = []
    for i in items:
        st = i.get("status")
        entries.append({
            "id": i.get("id"),
            "title": i.get("title"),
            "file": i.get("file"),
            "status": st,
            "declared": st in DECLARED,
            "where": locate(i),
            "outcome": has_outcome(i),
            "age_days": age(i.get("created"), today),
        })
    waiting = [e for e in entries if e["status"] in ("pending", "new", "processing")]

    # --- the task ledger ---------------------------------------------------
    led = yaml.safe_load((inbox / "_tasks.yaml").read_text(encoding="utf-8"))
    try:                                     # the ledger's own status module, if reachable
        sys.path.insert(0, os.path.expanduser("~/repos/vault-tools/todoist-task-pipeline"))
        import task_status
    except Exception:
        task_status = None
    tasks = [t for t in led.get("tasks", []) if is_open_task(t, task_status)]
    undated = [t for t in tasks if not t.get("due")]
    unaged = [t for t in tasks if not t.get("created")]
    orphans = [t for t in undated if not t.get("created")]   # neither date nor age

    def ctx(t):
        c = (t.get("context") or "").lower()
        c = re.split(r"[·—–\-]| \(", c)[0].strip()
        return c or "(ingen kontext)"

    groups = {}
    for t in orphans:
        groups.setdefault(ctx(t), []).append(
            {"id": t["id"], "task": t.get("task", ""), "priority": t.get("priority")})

    # --- the folder: a door, not a dwelling --------------------------------
    vf = view_files(vault)
    resident = {"_capture.md", "_frame.md", "_ideas.md", "_inbox.yaml", "_tasks.yaml",
                "CLAUDE.md"} | {v for v in vf.values() if v}
    files = sorted(p.name for p in inbox.iterdir()
                   if p.is_file() and not p.name.startswith("."))
    return {
        "vault": str(vault), "today": today.isoformat(), "stale_days": stale_days,
        "register": {
            "entries": len(entries),
            "waiting": len(waiting),
            "undeclared_status": sorted({e["status"] for e in entries if not e["declared"]}),
            "undeclared_count": sum(1 for e in entries if not e["declared"]),
            "file_missing": sum(1 for e in entries if e["file"] and not e["where"]),
            "no_outcome": sum(1 for e in entries if not e["outcome"]),
            "by_status": {s: sum(1 for e in entries if e["status"] == s)
                          for s in sorted({str(e["status"]) for e in entries})},
            "waiting_items": sorted(waiting, key=lambda e: -(e["age_days"] or 0)),
        },
        "ledger": {
            "open": len(tasks),
            "overdue": sum(1 for t in tasks
                           if as_date(t.get("due")) and as_date(t["due"]) < today),
            "undated": len(undated),
            "no_created": len(unaged),
            "unsortable": len(orphans),
            "groups": {k: v for k, v in sorted(groups.items(), key=lambda kv: -len(kv[1]))},
        },
        "folder": {
            "files": files,
            "unexpected": [f for f in files if f not in resident],
        },
        "movement": movement(vault, today),
    }


def render(sv: dict) -> str:
    r, l, f = sv["register"], sv["ledger"], sv["folder"]
    out = [f"# Inkorgen — läget {sv['today']}", "",
           "> **Genererad** ur `_inbox/` av `skills/inbox/survey.py --markdown`. Redigera inte",
           "> här: lägesdelen skrivs över vid nästa körning. Besluten hör i auditens `→`-rader.", ""]
    out += ["## Registret (`_inbox.yaml`)", "",
            "| Mått | Antal |", "|---|---|",
            f"| poster | {r['entries']} |",
            f"| **väntar på bearbetning** | **{r['waiting']}** |",
            f"| odeklarerat statusord | **{r['undeclared_count']}** |",
            f"| pekar på en fil som inte finns | **{r['file_missing']}** |",
            f"| utan registrerat utfall | {r['no_outcome']} |", ""]
    if r["undeclared_status"]:
        words = ", ".join(f"`{w}`" for w in r["undeclared_status"])
        out += [f"Odeklarerade ord i bruk: {words}. Enumet i `docs/schemas/inbox.md` är "
                "`pending | processing | processed | skipped`.", ""]
    out += ["| Status | Antal |", "|---|---|"]
    out += [f"| `{k}` | {v} |" for k, v in sorted(r["by_status"].items(), key=lambda kv: -kv[1])]
    out += [""]
    if r["waiting_items"]:
        out += ["### Väntar", "", "| Ålder | Post | Fil |", "|---|---|---|"]
        for e in r["waiting_items"]:
            a = f"{e['age_days']} dgr" if e["age_days"] is not None else "—"
            out.append(f"| {a} | {e['title'] or e['id']} | "
                       f"{'`'+str(e['file'])+'`' if e['file'] else '—'}"
                       f"{'' if e['where'] else ' **saknas**'} |")
        out += [""]
    out += ["## Uppgiftsregistret (`_tasks.yaml`)", "",
            "| Mått | Antal |", "|---|---|",
            f"| öppna | {l['open']} |",
            f"| **förfallna** | **{l['overdue']}** |",
            f"| utan datum | {l['undated']} |",
            f"| utan `created` | {l['no_created']} |",
            f"| **varken datum eller `created`** | **{l['unsortable']}** |", "",
            "De sista går inte att åldersbedöma, sortera eller skriva av — de syns bara för den",
            "som läser hela listan. Grupperade per kontext, störst först:", "",
            "| Kontext | Poster | Id |", "|---|---|---|"]
    for k, v in l["groups"].items():
        ids = " ".join(f"`#{x['id']}`" for x in sorted(v, key=lambda x: x["id"]))
        out.append(f"| **{k}** | {len(v)} | {ids} |")
    out += [""]
    if f["unexpected"]:
        out += ["## Filer i `_inbox/`", "",
                "*Regeln: en dörr, inte en bostad. Arbetsdokument flyttas ut till sitt riktiga hem.*",
                ""]
        out += [f"- `{x}`" for x in f["unexpected"]] + [""]
    return "\n".join(out)


# --- Proposing a bucket -----------------------------------------------------
# A prose heuristic, and labelled as one. It exists so a 129-row list can be
# scanned and accepted in blocks instead of read one entry at a time; the
# operator overrides any row. `sure` marks the rows where the signal is in the
# text itself rather than inferred from its shape.

DONE_MARKS = re.compile(
    r"\b(återkopplade|genomfört|genomförd|hölls|skickad|skickat|signerat|klart|klar|"
    r"avbockad|avklarad|startad|infört|löst|fixat|beslutat|lanserad|redan gjort|"
    r"är gjort|gjordes|blev )", re.IGNORECASE)
IMPERATIVE = re.compile(
    r"^(ring|ringa|messa|mejla|maila|skicka|boka|köp|köpa|kolla|hämta|fråga|följ|"
    r"följa|gå igenom|gå|sätt|sätta|skriv|skriva|ta |ta\b|få |få\b|bestäm|bestämma|"
    r"förbered|förbereda|avgör|avgöra|lägg|lägga|flytta|rätta|rensa|städa|uppdatera|"
    r"verifiera|kontrollera|stäm|stämma|hör |höra|svara|planera|undersök|undersöka|"
    r"installera|committa|pusha|avaktivera|arkivera|signera|slutför|slutföra|bevaka|"
    r"bygg|bygga|dema|exportera|kvantifiera|normalisera|peka|konvertera|döp|byt|byta)",
    re.IGNORECASE)
TOPIC = re.compile(r"^[A-ZÅÄÖ][\wåäöÅÄÖ\-/ ]{0,40}$")


def propose(row: dict, context: str, today: date) -> tuple[str, bool, str]:
    """(bucket, sure, why) for one ledger entry."""
    text = (row.get("task") or "").strip()
    first = text.split("\n")[0]

    # A context that names a date the world has passed.
    m = re.search(r"(\d{1,2})/(\d{1,2})\b", context or "")
    if m:
        try:
            d = date(today.year, int(m.group(2)), int(m.group(1)))
            if (today - d).days > 14:
                return ("ÖVERSPELAD", True,
                        f"kontexten pekar på {m.group(0)}, {(today - d).days} dagar sedan")
        except ValueError:
            pass

    hit = DONE_MARKS.search(text)
    if hit:
        return ("ÖVERSPELAD", True, f"texten säger ”{hit.group(0).strip()}” — formulerad i dåtid")

    if IMPERATIVE.match(first):
        return ("GÖRA", True, "börjar med en handling")

    if len(first) <= 45 and TOPIC.match(first) and not first.endswith(("?", ":")):
        return ("REFERENS", True, "ämne utan handling")

    if row.get("priority"):
        return ("GÖRA", False, f"har prio {row['priority']} men ingen tydlig handling")

    if "?" in first:
        return ("REFERENS", False, "en fråga, inte en uppgift")

    return ("GÖRA", False, "ingen tydlig signal — läs raden")


def propose_for(state: str, row: dict, today: date) -> tuple[str, bool, str]:
    """The bucket to offer, which depends on the state the entry is in."""
    text = (row.get("task") or "").strip()
    first = text.split("\n")[0]
    hit = DONE_MARKS.search(text)
    imp = bool(IMPERATIVE.match(first))

    # A recurring chore has no date on purpose, and the audit must not keep asking
    # for one. The entry declares itself with `recurring: true` -- a declaration,
    # not a guess from the context string, because routine entries share no naming
    # convention: some name the routine, some name the thing they maintain. An
    # overdue one falls through to the state logic below, since a date that passed
    # is a real signal even on a chore.
    if row.get("recurring") and state != "FÖRFALLNA":
        return ("LÅT STÅ", True, "återkommande rutin — deklarerad i registret")

    if state == "FÖRFALLNA":
        if hit:
            return ("AVSKRIV", True, f"texten säger ”{hit.group(0).strip()}”")
        if (row["age_days"] or 0) > 30:
            return ("NYTT DATUM", False, f"{row['age_days']} dagar sen — datumet är inte sant längre")
        return ("NYTT DATUM", False, "förfallen; sätt om eller avskriv")

    if state == "DATERADE FRAMÅT":
        return ("LÅT STÅ", True, "daterad framåt")

    if state == "ODATERADE MED PRIO":
        if hit:
            return ("AVSKRIV", True, f"texten säger ”{hit.group(0).strip()}”")
        if row.get("priority") in ("P0", "P1"):
            return ("SÄTT DATUM", True, "P0/P1 utan datum bryter mot _config/priority.md")
        return ("SÄTT DATUM", False, f"{row['priority']} utan datum — syns inte i vyn")

    # ODATERADE och UTAN DATUM OCH UTAN ÅLDER
    m = re.search(r"(\d{1,2})/(\d{1,2})\b", row.get("context_full") or "")
    if m:
        try:
            d = date(today.year, int(m.group(2)), int(m.group(1)))
            if (today - d).days > 14:
                return ("AVSKRIV", True,
                        f"kontexten pekar på {m.group(0)}, {(today - d).days} dagar sedan")
        except ValueError:
            pass
    if hit:
        return ("AVSKRIV", True, f"texten säger ”{hit.group(0).strip()}”")
    if imp:
        return ("SÄTT DATUM", True, "börjar med en handling")
    if len(first) <= 45 and TOPIC.match(first) and not first.endswith(("?", ":")):
        return ("REFERENS", True, "ämne utan handling")
    if "?" in first:
        return ("REFERENS", False, "en fråga, inte en uppgift")
    return ("SÄTT DATUM", False, "ingen tydlig signal — läs raden")


STATE_NOTE = {
    "FÖRFALLNA": "Datumet har passerat. Antingen är uppgiften gjord, eller är datumet inte sant längre.",
    "ODATERADE MED PRIO": "Prio satt men inget datum. En post utan datum kan aldrig vara P0/P1 "
                          "(`_config/priority.md`), och utan datum syns den inte i triagen.",
    "ODATERADE": "Har `created` men inget datum — går att åldersbedöma, men driver inget.",
    "UTAN DATUM OCH UTAN ÅLDER": "Varken datum eller `created`. Går inte att sortera, påminna om "
                                 "eller skriva av. Den svåraste gruppen.",
    "DATERADE FRAMÅT": "Ligger rätt. Listade för fullständighetens skull.",
}
ORDER = ["FÖRFALLNA", "ODATERADE MED PRIO", "UTAN DATUM OCH UTAN ÅLDER", "ODATERADE",
         "DATERADE FRAMÅT"]


def view_files(vault):
    """The vault's own names for the files this script must find by name (CR-171).

    A display filename is DATA, not a literal: `identifier_language` says the words a
    person reads live in a settings file so that changing one is a settings change. The
    triage document's name was hardcoded here, which meant a vault working in another
    language could not rename it without editing this script -- exactly the coupling the
    rule forbids, arrived after the rule shipped.

    Resolution: the suite's `ops-config/base.yaml` (where the shipped names live), then the
    vault's own `_config/base.yaml`, which wins. NO NAME IS WRITTEN IN THIS FILE -- a default
    spelled here would be the same literal one indirection further away, and the check added
    by CR-171 would be right to reject it. A key that resolves to nothing is simply absent
    from the result, and its file is then treated as ordinary content.
    """
    import yaml
    out = {}
    for f in (Path(__file__).resolve().parent.parent / "ops-config" / "base.yaml",
              Path(vault) / "_config" / "base.yaml"):
        try:
            if f.is_file():
                d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
                out.update({k: str(v) for k, v in (d.get("view_files") or {}).items() if v})
        except Exception:
            pass                                  # a settings file that will not parse is not fatal here
    return out


def venture_map(vault):
    """The operator's decided context -> venture map, if the vault declares one.

    `_config/verksamhet-karta.yaml`: the eight ventures of `_INDEX-verksamheter.md`
    plus three working states (`per-post`, `oklart`, `ej-namngiven`). Declared in
    the vault rather than in this code, because the ventures are the operator's and
    this tool only reports them.
    """
    import yaml
    f = vault / "_config" / "verksamhet-karta.yaml"
    if not f.is_file():
        return {}
    d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    return {str(k).strip().lower(): v for k, v in (d.get("karta") or {}).items()}


def portfolio_projects(vault):
    """Project names from the portfolio table, for validating `projekt:`."""
    f = vault / "_INDEX-projekt.md"
    if not f.is_file():
        return {}
    s = f.read_text(encoding="utf-8")
    try:
        sec = s[s.index("## PORTFÖLJEN"):s.index("### Sammanräkning")]
    except ValueError:
        sec = s
    out = {}
    for line in sec.split("\n"):
        if not (line.startswith("| ") and line.count("|") >= 7 and "---" not in line):
            continue
        cells = [c.strip() for c in line.split("|")]
        name = re.sub(r"[*└_ ]", "", cells[1]).strip()
        if not name or name == "Projekt":
            continue
        out[re.sub(r"[^a-z0-9åäö]", "", name.lower())] = cells[1].strip(" *└")
    return out


def match_project(ctx, projects, ventures=()):
    """A context matches a portfolio row when one is a prefix of the other.

    Prefix rather than equality: a context reads `bravo` where the portfolio row is
    `Kickoff 2026`. Equality matched 2 of 50 values on one vault; prefix is what makes
    the field checkable in both directions.
    """
    key = re.sub(r"[^a-z0-9åäö]", "", (ctx or "").lower())
    if not key:
        return None
    # CR-173: a context that IS a venture name is not a project abbreviation. Without this,
    # `acme` prefix-matches `Acme Omstart` and labels every Acme entry with one
    # project -- 104 of 125 on the measured vault, and falsely for nearly all of them.
    if key in {re.sub(r"[^a-z0-9åäö]", "", str(v).lower()) for v in ventures}:
        return None
    if len(key) < 3:
        # Too short to be a prefix of anything, but a row that short ('Ål') matches itself.
        return next((n for k, n in projects.items() if k == key), None)
    for pkey, name in projects.items():
        if pkey == key or pkey.startswith(key) or key.startswith(pkey):
            return name
    return None


NOPROJ = "utan projekt"


def render_living(vault, sv: dict, states: dict, today: date, ledgers=None) -> str:
    """One living view of the ledger: venture, then context, then the entries.

    Replaces two documents that covered the same entries in two groupings -- one by
    state, one by venture -- which is duplication, not two views. The venture is the
    operator's primary attribute; the state travels with each row instead of
    deciding the sections.

    `ledgers` (CR-195) is the folder-ledger list from `all_ledgers()`. Given and
    non-empty, every row gains a `Källa` cell, the header names the folder ledgers,
    and a stale ledger gets a note under each project heading its rows land in.
    None or empty is the inbox-only view, byte for byte what it was.
    """
    wide = bool(ledgers)
    stale = {g["source"]: g for g in (ledgers or []) if g["stale"]}
    vmap = venture_map(vault)
    projects = portfolio_projects(vault)
    OBJ = {"rutin": "Löpande ansvar", "väntar": "Löpande ansvar (bevakning)", "idé": "Idé",
           "reflektion": "Note / logg", "uppföljning": "ärendetyp", "samtal": "ärendetyp",
           "möte": "ärendetyp", "kontakt": "ärendetyp", "kolla": "ärendetyp",
           "uppföljningspunkter": "ärendetyp", "att kategorisera": "okategoriserad"}
    STATE = {"FÖRFALLNA": "förfallen", "ODATERADE MED PRIO": "prio utan datum",
             "UTAN DATUM OCH UTAN ÅLDER": "ingen ålder", "ODATERADE": "odaterad",
             "DATERADE FRAMÅT": "framåt"}
    rows = []
    for st, items in states.items():
        for r in items:
            ctx = re.split(r"\s*·\s*", (r.get("context_full") or "").strip())[0].lower() or "(tomt)"
            # A folder ledger's entry whose context the map does not know is placed by
            # its folder's top level, through the same map (CR-195).
            top = str(r.get("source") or "").split("/")[0].lower()
            rows.append({**r, "_state": st, "_ctx": ctx,
                         "_v": vmap.get(ctx) or (vmap.get(top) if top else None) or "**?**",
                         "_prop": propose_for(st, r, today)})
    UNSET = ("kontextstyrd", "oklart", "ej-namngiven", "**?**")
    STATE_ORDER = {"Personligt": 1, "kontextstyrd": 2, "oklart": 3, "ej-namngiven": 3}
    # CR-173: venture -> project -> entries. The context moves into the row, because the
    # operator reads the view by project and the slug was never the organising key.
    ventures = set(vmap.values())
    by_v = {}
    for r in rows:
        r["_pr"] = match_project(r["_ctx"], projects, ventures)
        by_v.setdefault(r["_v"], {}).setdefault(r["_pr"] or NOPROJ, []).append(r)

    mv = sv.get("movement") or {}
    moved = mv.get("closed_today", 0) + mv.get("cancelled_today", 0)
    l = sv["ledger"]
    if wide:
        out = [f"# Uppgifter — levande vy, {sv['today']}", "",
               "> **Genererad** ur `_inbox/_tasks.yaml`, varje lokalt mappregister (`<mapp>/_tasks.yaml`),",
               "> `_config/verksamhet-karta.yaml` och PORTFÖLJEN. Samma filnamn varje gång: håll den",
               "> öppen. Kör om med `survey.py --vault \"$VAULT\" --table --markdown`.",
               "> `Källa` är mappen vars `_tasks.yaml` raden står i: där skrivs beslutet.", ""]
    else:
        out = [f"# Uppgifter — levande vy, {sv['today']}", "",
               "> **Genererad** ur `_inbox/_tasks.yaml`, `_config/verksamhet-karta.yaml` och",
               "> PORTFÖLJEN. Samma filnamn varje gång: håll den öppen. Kör om med",
               "> `survey.py --vault \"$VAULT\" --table --markdown`.", ""]
    out += ["**Verksamhet, sedan projekt, sedan posterna.** Kontexten står per rad; tillståndet",
           "(förfallen, ingen ålder …) följer med raden i stället för att bestämma sektionerna.", ""]
    if moved:
        out += [f"**I dag: {mv.get('closed_today',0)} avbockade, "
                f"{mv.get('cancelled_today',0)} avskrivna — {moved} poster ur registret.**", ""]
    tally = {}
    for r in rows:
        tally[r["_prop"][0]] = tally.get(r["_prop"][0], 0) + 1
    sure = sum(1 for r in rows if r["_prop"][1])
    if wide:
        n_f = sum(g["open"] for g in ledgers)
        unstamped = sum(1 for g in ledgers if not g["last_updated"])
        out += [f"**{len(rows) - n_f} poster i inkorgens register och {n_f} i {len(ledgers)} "
                f"mappregister.** {len(stale)} av mappregistren har inte rörts på mer än "
                f"{sv['stale_days']} dagar medan mappen har rört sig; de har en not under sitt projekt."
                + (f" {unstamped} saknar `last_updated` och kan inte bedömas." if unstamped else ""),
                ""]
    open_n = len(rows) if wide else l['open']
    out += [f"**{open_n} öppna poster.** Förslagen: "
            + " · ".join(f"**{v} {k}**" for k, v in sorted(tally.items(), key=lambda kv: -kv[1]))
            + f". **{sure}** har signalen i texten (✓), {len(rows)-sure} är gissningar (?).", "",
            "**Godta:** tom = förslaget gäller. Datum (`261027`) · `R` referens · `Ö` avskriv · `S` låt stå.",
            ""]
    out += ["| Verksamhet | Poster | Varav att läsa |", "|---|---|---|"]
    for v in sorted(by_v, key=lambda x: (STATE_ORDER.get(x, 0), x)):
        n = sum(len(i) for i in by_v[v].values())
        unread = sum(1 for cs in by_v[v].values() for r in cs if not r["_prop"][1])
        label = {"kontextstyrd": "— *(kontextstyrda)*", "oklart": "*obeslutade*",
                 "ej-namngiven": "*ej namngivna*", "**?**": "*utan karta*"}.get(v, f"**{v}**")
        out.append(f"| {label} | {n} | {unread} |")
    out += ["", "---", ""]

    for v in sorted(by_v, key=lambda x: (STATE_ORDER.get(x, 0), x)):
        cs = by_v[v]
        n = sum(len(i) for i in cs.values())
        head = {"kontextstyrd": "Kontextstyrda — ärendetypen är det primära",
                "oklart": "Obeslutad verksamhet", "ej-namngiven": "Kom inte upp i genomgången",
                "**?**": "Utan post i kartan"}.get(v, v)
        out += [f"## {head} — {n} {'post' if n == 1 else 'poster'}", ""]
        if v == "kontextstyrd":
            out += ["*Hör inte till någon affär. Tom verksamhet är ett svar, inte en lucka.*", ""]
        elif v == "Fria projekt":
            out += ["*Byggt för egen räkning — beslutstestets steg 7. Inte Personligt, som är livet.*", ""]
        vlabel = "—" if v in UNSET else v
        for pr, items in sorted(cs.items(), key=lambda kv: (kv[0] == NOPROJ, -len(kv[1]), kv[0])):
            label_p = pr if pr == NOPROJ else f"**{pr}**"
            head_p = label_p if v in UNSET else f"{vlabel} · {label_p}"
            n_p = "post" if len(items) == 1 else "poster"
            out += [f"### {head_p} — {len(items)} {n_p}", ""]
            ctxs = sorted({r["_ctx"] for r in items})
            if len(ctxs) > 1:
                out += ["*Kontexter: " + " · ".join(f"`{c}`" for c in ctxs[:12])
                        + (f" och {len(ctxs)-12} till" if len(ctxs) > 12 else "") + "*", ""]
            ot = {OBJ.get(c, "") for c in ctxs} - {""}
            if len(ot) == 1:
                out += [f"*{ot.pop()}*", ""]
            # CR-195: a ledger that has not moved while its folder has is said once per
            # project it contributes to, above the rows it holds.
            for src in sorted({r.get("source") for r in items if r.get("source") in stale}):
                g = stale[src]
                out += [f"*`{src}/_tasks.yaml` har inte rörts sedan "
                        f"{g['last_updated'].strftime('%y%m%d')}; mappen har rört sig "
                        f"(senaste daterade fil {g['newest'].strftime('%y%m%d')}).*", ""]
            if wide:
                out += ["| # | Kontext | Källa | Läge | Uppgift | Förslag | | Godta |",
                        "|---|---|---|---|---|---|---|---|"]
            else:
                out += ["| # | Kontext | Läge | Uppgift | Förslag | | Godta |",
                        "|---|---|---|---|---|---|---|"]
            # CR-173: in a project group the age is what ranks a row. In an `utan projekt`
            # group the context is the only thing that distinguishes one row from the next,
            # so rows cluster by context and then run in id order (operator, 261105).
            if pr == NOPROJ:
                order = lambda r: (r["_ctx"], r.get("source") or "", id_key(r["id"]))
            else:
                order = lambda r: (-(r.get("age_days") or 0), r.get("source") or "", id_key(r["id"]))
            for r in sorted(items, key=order):
                b, s_, _w = r["_prop"]
                t = " ".join((r.get("task") or "").split())
                t = t[:70].rsplit(" ", 1)[0] + "…" if len(t) > 70 else t
                pri = f" `{r['priority']}`" if r.get("priority") else ""
                st = STATE.get(r["_state"], r["_state"])
                age = f"{r['age_days']} d" if r.get("age_days") else (r.get("due") or "")
                lage = f"{st} {age}".strip()
                # CR-173: venture and project now sit in the heading two levels up; the
                # context is what distinguishes one row from the next inside a project.
                kalla = f" `{r.get('source') or '_inbox'}` |" if wide else ""
                out.append(f"| `#{r['id']}`{pri} | `{r['_ctx']}` |{kalla} {lage} | {t} | "
                           f"**{b}** | {'✓' if s_ else '?'} | |")
            out += [""]
    return "\n".join(out)



def render_undated(sv: dict, detail: dict) -> str:
    """The full, working list of ledger entries that carry neither a date nor an age.

    Replaces a hand-written file that had to be re-verified by hand each time it
    was opened: on 2026-10-20 the counts in its header were thirteen days old and
    seven of the entries it listed had been closed since. The grouping, the test
    and the three buckets are its own -- only the measuring is new.
    """
    l = sv["ledger"]
    out = [f"# Odaterade poster — {sv['today']}", "",
           "> **Genererad** ur `_inbox/_tasks.yaml` av `skills/inbox/survey.py --undated --markdown`.",
           "> Sortera i filen om du vill, men skriv besluten i",
           "> [`261020-audit-inkorg.md`](261020-audit-inkorg.md) — den här skrivs över vid nästa körning.",
           "",
           f"**{l['unsortable']} poster** har varken `due` eller `created`. Av {l['open']} öppna är",
           f"{l['undated']} odaterade och {l['no_created']} saknar `created`; det är skärningen som",
           "listas här.", "",
           "**Felet är inte att de är många.** Utan `created` kan ingen åldersregel tillämpas, ingen",
           "vy sortera dem och ingen påminnelse utlösas. De syns bara för den som läser hela listan,",
           "vilket ingen gör. Städningen är engångsarbete; att fältet kan utelämnas vid skapandet är",
           "det som bygger upp högen igen.", "",
           "---", "",
           "## Så här går genomgången", "",
           "Tre hinkar per post. Ta dem gruppvis, inte i id-ordning.", "",
           "| Hink | Innebär | Vad som händer |", "|---|---|---|",
           "| **GÖRA** | Ska faktiskt göras | Får **datum** och prioritet. Utan datum hamnar den här igen |",
           "| **REFERENS** | Värt att minnas, ingen åtgärd | Flyttas **ut ur `_tasks.yaml`** till `_ideas.md` eller rätt projektmapp |",
           "| **ÖVERSPELAD** | Gjord, obsolet eller tappad | Avskrivs med skäl |", "",
           "**Testet för REFERENS:** finns det en handling med ett slut? *\"Messa Ola Gravenfors\"* är",
           "en handling. *\"Bolagen, bolagsstrukturen och tankar framåt\"* är ett ämne — det hör inte i",
           "ett uppgiftsregister.", "", "---", ""]
    for ctx, rows in detail.items():
        out += [f"## {ctx} — {len(rows)} poster", ""]
        for r in rows:
            pri = f" `{r['priority']}`" if r.get("priority") else ""
            out.append(f"### `#{r['id']}`{pri}")
            out.append("")
            out.append(r["task"].strip())
            if r.get("context_full") and r["context_full"].lower() != ctx:
                out.append("")
                out.append(f"*Kontext: {r['context_full']}*")
            if r.get("notes"):
                out.append("")
                out.append(f"*{len(r['notes'])} not{'' if len(r['notes'])==1 else 'er'} i registret.*")
            out += ["", "- [ ] GÖRA — datum: ______  prio: ____", "- [ ] REFERENS — till: ______",
                    "- [ ] ÖVERSPELAD — skäl: ______", ""]
    return "\n".join(out)


def id_key(v):
    """Sort key for a ledger id: integers in order, then anything else as text.

    Integers sort exactly as before; a ledger with one string id among integers no
    longer raises, which a sort on the raw value does (CR-195)."""
    return (0, v, "") if isinstance(v, int) and not isinstance(v, bool) else (1, 0, str(v))


def all_open(vault, today, ledger=None, source=None, fallback_context=None):
    """Every open ledger entry, bucketed by the state it is actually in.

    `undated_detail` covered only the entries with neither date nor age -- the
    hardest group, but 129 of 292. A sweep of the register needs all of them, and
    the proposal differs by state: an overdue entry needs a new date or a reason,
    a dateless one needs a date or a different home.

    `ledger` defaults to the inbox's. For a folder ledger (CR-195), `source` is the
    folder relative to the vault -- it goes into every row as `source` and becomes
    the `Källa` cell -- and `fallback_context` stands in for an entry with no
    `context` of its own (the ledger's `context:`, else the folder).
    """
    import yaml, os, sys as _s
    path = ledger or (vault / "_inbox" / "_tasks.yaml")
    led = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    try:
        _s.path.insert(0, os.path.expanduser("~/repos/vault-tools/todoist-task-pipeline"))
        import task_status
    except Exception:
        task_status = None
    states = {"FÖRFALLNA": [], "DATERADE FRAMÅT": [], "ODATERADE MED PRIO": [],
              "ODATERADE": [], "UTAN DATUM OCH UTAN ÅLDER": []}
    for t in (led.get("tasks") if isinstance(led, dict) else None) or []:
        if source is not None and (not isinstance(t, dict) or "id" not in t):
            continue                      # a folder ledger's malformed entry is not the inbox's to report
        if not is_open_task(t, task_status):
            continue
        d = as_date(t.get("due"))
        row = {"id": t["id"], "task": t.get("task", ""), "priority": t.get("priority"),
               "context_full": t.get("context"), "notes": t.get("notes") or [],
               "due": t.get("due"), "created": t.get("created"),
               "recurring": bool(t.get("recurring")),
               "age_days": (today - d).days if d and d < today else None}
        if source is not None:
            row["context_full"] = t.get("context") or fallback_context
            row["notes"] = t.get("notes") if isinstance(t.get("notes"), list) else []
            row["source"] = source
        if d and d < today:
            states["FÖRFALLNA"].append(row)
        elif d:
            states["DATERADE FRAMÅT"].append(row)
        elif not t.get("created"):
            states["UTAN DATUM OCH UTAN ÅLDER"].append(row)
        elif t.get("priority"):
            states["ODATERADE MED PRIO"].append(row)
        else:
            states["ODATERADE"].append(row)
    for k in states:
        states[k].sort(key=lambda r: (-(r["age_days"] or 0), id_key(r["id"])))
    return {k: v for k, v in states.items() if v}


# --- Every ledger (CR-195) ------------------------------------------------------
# The review surface is built from this script, and a vault's rule is that tasks are
# reviewed there and nowhere else. Built from the inbox ledger alone, it could not
# show a folder ledger at all -- 15 of them with open entries untouched for 30 to
# 270 days on the measured vault, one with 42 open.

# The config chain a folder's `workflows.task_ledger` is read from, nearest first --
# the same files `ops-config/profiles.py` walks.
LEDGER_CHAIN = (Path(".claude") / "ops-config.yaml", Path("_ops.yaml"),
                Path("_config") / "base.yaml")


def _walk_skip():
    """The contract's walk_skip module, or None when it cannot be imported."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ops-base"))
        import walk_skip
        return walk_skip
    except Exception:
        return None


def _skipped(name, vault, ws):
    if name.startswith("."):
        return True                       # a dot-folder is unreachable by scanners (CR-038)
    return bool(ws and ws.skip(name, vault))


def ledger_mode(vault, folder):
    """The effective `workflows.task_ledger.mode` for a folder: nearest declaration wins.

    Walked from the folder up to the vault root, never above it; absent everywhere
    means `local` (CR-040)."""
    import yaml
    vault = Path(vault).resolve()
    for d in [Path(folder).resolve(), *Path(folder).resolve().parents]:
        for name in LEDGER_CHAIN:
            f = d / name
            if not f.is_file():
                continue
            try:
                doc = yaml.safe_load(f.read_text(encoding="utf-8"))
            except Exception:
                continue
            tl = ((doc.get("workflows") or {}).get("task_ledger") if isinstance(doc, dict) else None)
            if isinstance(tl, dict) and tl.get("mode"):
                return str(tl["mode"]).strip().lower()
        if d == vault:
            break
    return "local"


def folder_ledgers(vault):
    """Every local `_tasks.yaml` except the inbox's, as paths, in walk order."""
    vault = Path(vault).resolve()
    ws = _walk_skip()
    out = []
    for dp, dn, fn in os.walk(vault):
        dn[:] = sorted(d for d in dn if not _skipped(d, vault, ws))
        here = Path(dp)
        if here == vault / "_inbox" or "_tasks.yaml" not in fn:
            continue
        if ledger_mode(vault, here) == "local":
            out.append(here / "_tasks.yaml")
    return out


def newest_dated(folder, vault, today):
    """The newest `YYMMDD-` file in a folder and below it, not past today.

    A subfolder with a ledger of its own is that ledger's activity and is not
    entered; skipped folders are skipped here too."""
    ws = _walk_skip()
    best = None
    for dp, dn, fn in os.walk(folder):
        dn[:] = [d for d in dn if not _skipped(d, vault, ws)
                 and not (Path(dp) / d / "_tasks.yaml").is_file()]
        for f in fn:
            d = as_date(f) if DATE.match(f) and f[6:7] == "-" else None
            if d and d <= today and (best is None or d > best):
                best = d
    return best


def all_ledgers(vault, today, stale_days=30, folders="stale"):
    """(states, ledgers): the inbox's open entries plus every folder ledger's.

    `ledgers` holds one record per folder ledger that has open entries: its source
    (the folder, relative to the vault), the open count, `last_updated`, the newest
    dated file in the folder, and whether the ledger is stale -- it lags that file
    by more than `stale_days`, the threshold of `/ops check` class 2. A ledger with
    no `last_updated` cannot be measured: it is never called stale, and the header
    counts it instead."""
    import yaml
    vault = Path(vault).resolve()
    states = all_open(vault, today)
    ledgers = []
    for path in folder_ledgers(vault):
        folder = path.parent
        src = str(folder.relative_to(vault))
        try:
            doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception:
            continue                       # an unreadable ledger is /ops check's finding
        if not isinstance(doc, dict):
            continue
        ctx = str(doc.get("context") or "").strip() or src
        got = all_open(vault, today, ledger=path, source=src, fallback_context=ctx)
        n = sum(len(v) for v in got.values())
        if not n:
            continue
        last = as_date(doc.get("last_updated"))
        newest = newest_dated(folder, vault, today)
        stale = bool(newest and last and (newest - last).days > stale_days)
        if folders == "stale":
            # CR-195 correction: the review surface takes only what needs a decision from a
            # folder ledger -- a stale ledger's overdue or P0/P1 entries. `--folders all` shows all.
            if not stale:
                continue
            got = {k: [r for r in rows if k == "FÖRFALLNA" or r.get("priority") in ("P0", "P1")]
                   for k, rows in got.items()}
            got = {k: v for k, v in got.items() if v}
            n = sum(len(v) for v in got.values())
            if not n:
                # a stale ledger with nothing urgent still gets its note, counted as 0 rows
                ledgers.append({"source": src, "open": 0, "last_updated": last,
                                "newest": newest, "stale": stale})
                continue
        ledgers.append({"source": src, "open": n, "last_updated": last, "newest": newest,
                        "stale": stale})
        for k, rows in got.items():
            states.setdefault(k, []).extend(rows)
    order = {k: i for i, k in enumerate(("FÖRFALLNA", "DATERADE FRAMÅT", "ODATERADE MED PRIO",
                                          "ODATERADE", "UTAN DATUM OCH UTAN ÅLDER"))}
    for k in states:
        states[k].sort(key=lambda r: (-(r["age_days"] or 0), r.get("source") or "",
                                      id_key(r["id"])))
    return {k: states[k] for k in sorted(states, key=lambda k: order.get(k, 99))}, ledgers


def ctx_of(row):
    c = (row.get("context_full") or "").lower()
    c = re.split(r"[·—–\-]| \(", c)[0].strip()
    return c or "(ingen kontext)"


def undated_detail(vault, today):
    """Kept for `--undated`: only the entries with neither date nor age."""
    rows = {}
    for r in all_open(vault, today).get("UTAN DATUM OCH UTAN ÅLDER", []):
        rows.setdefault(ctx_of(r), []).append(r)
    for c in rows:
        rows[c].sort(key=lambda r: r["id"])
    return {k: v for k, v in sorted(rows.items(), key=lambda kv: (-len(kv[1]), kv[0]))}


def render_migration(vault, today, states) -> str:
    """The context migration worksheet, ordered venture first.

    Column order is the operator's: **venture, then context, then project.** The
    venture is the attribute that decides where a thing belongs; the context is
    what the ledger happens to say today; the project is optional and only exists
    when the portfolio has a row. Ordering it any other way put the least decided
    column first and read as noise (the maintainer, 2026-10-20).
    """
    vmap = venture_map(vault)
    projects = portfolio_projects(vault)
    OBJ = {"rutin": "Löpande ansvar", "väntar": "Löpande ansvar (bevakning)", "idé": "Idé",
           "reflektion": "Note / logg", "uppföljning": "ärendetyp", "samtal": "ärendetyp",
           "möte": "ärendetyp", "kontakt": "ärendetyp", "kolla": "ärendetyp",
           "uppföljningspunkter": "ärendetyp", "att kategorisera": "okategoriserad"}
    rows = {}
    for st, items in states.items():
        for r in items:
            first = re.split(r"\s*·\s*", (r.get("context_full") or "").strip())[0].lower() or "(tomt)"
            rows.setdefault(first, []).append(r)
    # Personligt sist bland verksamheterna ("livet, inte affären" — _INDEX-verksamheter.md),
    # sedan de kontextstyrda, sedan det obeslutade.
    STATE_ORDER = {"Personligt": 1, "kontextstyrd": 2, "oklart": 3, "ej-namngiven": 3}
    def sort_key(kv):
        ctx, items = kv
        v = vmap.get(ctx, "")
        return (STATE_ORDER.get(v, 0), -len(items), ctx)
    body, groups = [], {}
    for ctx, items in sorted(rows.items(), key=sort_key):
        v = vmap.get(ctx) or "**?**"
        groups.setdefault(v, []).append((ctx, items))
    out = [f"# Migrering: kontext → verksamhet · projekt — {today.isoformat()}", "",
           "> **Genererad** ur `_inbox/_tasks.yaml`, `_config/verksamhet-karta.yaml` och",
           "> PORTFÖLJEN i `_INDEX-projekt.md`. Besluten bor i kartan, inte här: ändra där och",
           "> kör om. Normkällor: `_INDEX-objektmodell.md` (sju objekttyper),",
           "> `_INDEX-verksamheter.md` (åtta verksamheter).", "",
           "**Kolumnordning:** verksamhet först, sedan kontext, sedan projekt. Verksamheten är",
           "det attribut som avgör var en sak hör; kontexten är vad registret råkar säga i dag.", ""]
    tot = sum(len(i) for _, i in rows.items())
    UNSET = ("kontextstyrd", "oklart", "ej-namngiven", "**?**")
    decided = sum(len(i) for v, gs in groups.items() for _, i in gs if v not in UNSET)
    ctxled = sum(len(i) for _, i in groups.get("kontextstyrd", []))
    out += [f"**{len(rows)} kontextvärden över {tot} öppna poster.** "
            f"{decided} har en verksamhet, {ctxled} är kontextstyrda "
            f"(ärendetypen är det primära — verksamhet kan saknas och det är korrekt), "
            f"{tot - decided - ctxled} är obeslutade.", ""]
    for v in sorted(set(groups), key=lambda x: (STATE_ORDER.get(x, 0), x)):
        gs = groups[v]
        n = sum(len(i) for _, i in gs)
        label = {"kontextstyrd": "Kontextstyrda — ärendetypen är det primära attributet",
                 "oklart": "Obeslutade",
                 "ej-namngiven": "Kom inte upp i genomgången"}.get(v, v)
        out += [f"## {label} — {n} poster", ""]
        if v == "kontextstyrd":
            out += ["*Dessa hör inte till någon affär. Att verksamhetskolumnen är tom är ett",
                    "svar, inte en lucka — `_INDEX-verksamheter.md` binder en verksamhet till",
                    "*vems affär*, och en uppföljning eller en bevakning är ingens.*", ""]
        elif v == "Fria projekt":
            out += ["*Byggt för egen räkning, ingen såld produkt — beslutstestets steg 7 i",
                    "`_INDEX-verksamheter.md`. Skilt från Personligt, som är livet utan affär.*", ""]
        for ctx, items in sorted(gs, key=lambda kv: -len(kv[1])):
            pr = match_project(ctx, projects)
            ot = OBJ.get(ctx, "")
            head = f"### `{ctx}` — {len(items)} poster"
            if pr:
                head += f" · projekt **{pr}**"
            if ot:
                head += f" · *{ot}*"
            out += [head, "",
                    "| # | Ålder | Uppgift | Godta |", "|---|---|---|---|"]
            for r in sorted(items, key=lambda r: (-(r.get("age_days") or 0), r["id"])):
                t = " ".join((r.get("task") or "").split())
                t = t[:96].rsplit(" ", 1)[0] + "…" if len(t) > 96 else t
                pri = f" `{r['priority']}`" if r.get("priority") else ""
                a = (f"{r['age_days']} d" if r.get("age_days")
                     else (r.get("due") or ("—" if r.get("created") else "ingen ålder")))
                out.append(f"| `#{r['id']}`{pri} | {a} | {t} | |")
            out += [""]
    objrows = [c for c in rows if c in OBJ]
    out += ["---", "",
            "## Vad kartan visar", "",
            f"- **{len(rows)} kontextvärden** över {tot} öppna poster.",
            f"- **{decided} poster** har en avgjord verksamhet, **{tot - decided}** väntar.",
            f"- **{sum(1 for c in rows if match_project(c, projects))} av {len(rows)}** värden "
            "matchar en rad i PORTFÖLJEN och kan därmed bära ett `projekt:`.",
            f"- **{len(objrows)} värden är inte kategorier** utan andra objekttyper eller "
            "ärendetyper, och bryter järnregel 1: "
            + ", ".join(f"`{c}`" for c in sorted(objrows)) + ".", "",
            "Järnregel 2 säger att de märks om och flyttas — aldrig raderas.", ""]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--vault", help="vault root (default: $VAULT_ROOT or cwd)")
    ap.add_argument("--today", help="YYYY-MM-DD (default: today)")
    ap.add_argument("--markdown", action="store_true",
                    help="render the selected view as markdown; alone, the situation half")
    ap.add_argument("--stale-days", type=int, default=30)
    ap.add_argument("--migration", action="store_true",
                    help="the context -> venture worksheet, venture column first")
    ap.add_argument("--table", action="store_true",
                    # CR-138: with --markdown this is the operator-facing audit, and it
                    # covers every open entry -- not only the undated ones.
                    help="every open entry as one row each, with a proposed bucket")
    ap.add_argument("--undated", action="store_true",
                    help="the full working list of entries with neither date nor age")
    ap.add_argument("--folders", choices=("stale", "all"), default="stale",
                    # CR-195 correction: by default only stale folder ledgers' overdue and P0/P1
                    # entries join the view (with every stale ledger's note); `all` is the full read.
                    help="with --table: which folder-ledger rows join the view (default: stale)")
    ap.add_argument("--inbox-only", action="store_true",
                    # CR-195: --table reads every local ledger; this keeps the inbox's alone.
                    help="with --table: the inbox ledger only, as before CR-195")
    a = ap.parse_args(argv)
    root = Path(a.vault or os.environ.get("VAULT_ROOT") or ".").expanduser().resolve()
    if not (root / "_inbox").is_dir():
        print(f"no _inbox at {root}", file=sys.stderr)
        return 2
    today = date.fromisoformat(a.today) if a.today else date.today()
    sv = survey(root, today, a.stale_days)
    if a.migration:
        states = all_open(root, today)
        print(render_migration(root, today, states))
        return 0
    if a.table:
        ledgers = None
        if a.inbox_only:
            states = all_open(root, today)
        else:
            states, ledgers = all_ledgers(root, today, a.stale_days, a.folders)
            if not ledgers:                # no folder ledger has an open entry: the inbox view
                states = all_open(root, today)
        print(render_living(root, sv, states, today, ledgers) if a.markdown
              else json.dumps(states, ensure_ascii=False, indent=2))
        return 0
    if a.undated:
        detail = undated_detail(root, today)
        print(render_undated(sv, detail) if a.markdown
              else json.dumps(detail, ensure_ascii=False, indent=2))
        return 0
    print(render(sv) if a.markdown else json.dumps(sv, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
