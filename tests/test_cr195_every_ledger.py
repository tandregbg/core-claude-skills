"""CR-195: the task view reads every local ledger, not only the inbox register.

The review surface is built by `survey.py --table --markdown`, and tasks are reviewed
there and nowhere else -- so a folder ledger it cannot read has no review at all. These
tests build a vault on disk with an inbox ledger and several folder ledgers, run the
generator, and check what joins the view, what stays out, the `Källa` cell, the stale
note, and that `--inbox-only` is the view as it was.

Invented data throughout: Acme, Bravo, Bob, Ravi.

    python3 -m unittest tests.test_cr195_every_ledger
"""
import contextlib
import datetime
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "inbox"))
import survey as sv  # noqa: E402

TODAY = datetime.date(2026, 11, 20)

INBOX_LEDGER = """tasks:
  - id: 1
    task: Ring Bob om avtalet
    context: acme
    status: pending
    due: "261101"
    created: "261001"
  - id: 2
    task: Skicka underlaget till Ravi
    context: bravo
    status: pending
    created: "261001"
"""

REGISTER = """items:
  - id: in-1
    title: A note
    file: note-one.md
    status: pending
    created: "261101"
"""

KARTA = """karta:
  acme: Acme
  bravo: Bravo
"""

PORTFOLIO = """# Projekt

## PORTFÖLJEN

| Projekt | Verksamhet | Läge | Nästa | Ägare | Datum | Not |
|---|---|---|---|---|---|---|
| Acme Rollout | Acme | aktiv | — | — | — | — |

### Sammanräkning
"""

# Stale: last touched 260801, the folder has a summary from 261015 (75 days later).
STALE = """version: 2
context: acme-rollout
scope: project
last_updated: 260801
next_id: 4
tasks:
  - id: 1
    task: Boka workshop med Bob
    priority: P2
    status: pending
    created: "260720"
  - id: 2
    task: Klar sedan länge
    priority: P3
    status: completed
    created: "260720"
  - id: "x-3"
    task: Ett id som är text
    priority: P3
    status: pending
    created: "260721"
"""

# Fresh: touched 261015, newest file 261020.
FRESH = """version: 2
context: acme
scope: org
last_updated: 261015
next_id: 2
tasks:
  - id: 1
    task: Skriv kvartalsbrevet
    priority: P2
    status: pending
    created: "261010"
"""

# No stamp: cannot be measured, counted in the header and never noted.
UNSTAMPED = """version: 2
context: bob
scope: contact
next_id: 2
tasks:
  - id: 1
    task: Fråga Bob om resan
    priority: P3
    status: pending
    created: "261001"
"""

# Declared external: its folder contributes no rows even though a ledger file exists.
EXTERNAL = """version: 2
context: bravo-app
scope: project
last_updated: 260101
next_id: 2
tasks:
  - id: 1
    task: Ska aldrig synas
    priority: P1
    status: pending
    created: "260101"
"""

HIDDEN = """tasks:
  - id: 1
    task: Arkiverad och dold
    priority: P1
    status: pending
    created: "260101"
"""

ONLY_CLOSED = """version: 2
context: bravo
last_updated: 260101
tasks:
  - id: 1
    task: Redan gjord
    priority: P3
    status: completed
    created: "260101"
"""


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def base_vault(root: Path):
    write(root / "_inbox" / "_tasks.yaml", INBOX_LEDGER)
    write(root / "_inbox" / "_inbox.yaml", REGISTER)
    write(root / "_inbox" / "note-one.md", "a note\n")
    write(root / "_config" / "verksamhet-karta.yaml", KARTA)
    write(root / "_INDEX-projekt.md", PORTFOLIO)


def full_vault(root: Path):
    base_vault(root)
    write(root / "acme" / "_projects" / "rollout" / "_tasks.yaml", STALE)
    write(root / "acme" / "_projects" / "rollout" / "261015-summary-acme-rollout.md", "x\n")
    write(root / "acme" / "_tasks.yaml", FRESH)
    write(root / "acme" / "261020-summary-acme-veckomöte.md", "x\n")
    write(root / "_contacts" / "bob" / "_tasks.yaml", UNSTAMPED)
    write(root / "_contacts" / "bob" / "261101-summary-Bob.md", "x\n")
    write(root / "bravo" / "_ops.yaml", "workflows:\n  task_ledger:\n    mode: external\n")
    write(root / "bravo" / "_projects" / "app" / "_tasks.yaml", EXTERNAL)
    write(root / "bravo" / "_projects" / "done" / "_tasks.yaml", ONLY_CLOSED)
    write(root / "bravo" / "_projects" / "done" / "_ops.yaml",
          "workflows:\n  task_ledger:\n    mode: local\n")
    write(root / "acme" / ".archive" / "old" / "_tasks.yaml", HIDDEN)
    write(root / "_toread" / "_tasks.yaml", HIDDEN)


def cli(vault: Path, *flags) -> str:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = sv.main(["--vault", str(vault), "--today", TODAY.isoformat(), "--table", *flags])
    assert rc == 0
    return buf.getvalue()


def body_rows(audit):
    return [l for l in audit.splitlines() if l.startswith("| `#")]


def cells(row):
    return [c.strip() for c in row.split("|")[1:-1]]


class EveryLedger(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.vault = Path(cls._tmp.name).resolve() / "vault"
        full_vault(cls.vault)
        cls.bare = Path(cls._tmp.name).resolve() / "bare"
        base_vault(cls.bare)
        cls.audit = cli(cls.vault, "--markdown", "--folders", "all")

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def rows_from(self, source):
        return [r for r in body_rows(self.audit) if cells(r)[2] == f"`{source}`"]

    # --- what is read --------------------------------------------------------------
    def test_local_folder_ledgers_are_found_and_the_rest_are_not(self):
        found = {str(p.parent.relative_to(self.vault)) for p in sv.folder_ledgers(self.vault)}
        self.assertIn("acme", found)
        self.assertIn("acme/_projects/rollout", found)
        self.assertIn("_contacts/bob", found)
        self.assertIn("bravo/_projects/done", found, "a nearer `local` overrides the org's external")
        self.assertNotIn("bravo/_projects/app", found, "an external folder contributes nothing")
        self.assertNotIn("_inbox", found, "the inbox ledger is read once, as before")
        self.assertFalse(any(".archive" in f or "_toread" in f for f in found), found)

    def test_ledger_mode_nearest_declaration_wins(self):
        self.assertEqual(sv.ledger_mode(self.vault, self.vault / "bravo" / "_projects" / "app"),
                         "external")
        self.assertEqual(sv.ledger_mode(self.vault, self.vault / "bravo" / "_projects" / "done"),
                         "local")
        self.assertEqual(sv.ledger_mode(self.vault, self.vault / "acme"), "local")

    def test_open_entries_from_folder_ledgers_join_the_view(self):
        self.assertIn("Boka workshop med Bob", self.audit)
        self.assertIn("Ett id som är text", self.audit, "a text id among integers does not break the sort")
        self.assertIn("Skriv kvartalsbrevet", self.audit)
        self.assertIn("Fråga Bob om resan", self.audit)
        for absent in ("Klar sedan länge", "Ska aldrig synas", "Arkiverad och dold", "Redan gjord"):
            self.assertNotIn(absent, self.audit)

    def test_every_open_entry_appears_exactly_once(self):
        self.assertEqual(len(body_rows(self.audit)), 2 + 2 + 1 + 1)
        self.assertIn("**6 öppna poster.**", self.audit)
        self.assertIn("**2 poster i inkorgens register och 4 i 3 mappregister.**", self.audit)

    # --- the Källa cell -----------------------------------------------------------------
    def test_every_row_names_its_ledger_in_a_kalla_cell(self):
        self.assertIn("| # | Kontext | Källa | Läge | Uppgift | Förslag | | Godta |", self.audit)
        for r in body_rows(self.audit):
            self.assertEqual(len(cells(r)), 8, r)
        self.assertEqual(len(self.rows_from("_inbox")), 2)
        self.assertEqual(len(self.rows_from("acme/_projects/rollout")), 2)
        self.assertEqual(len(self.rows_from("acme")), 1)
        self.assertEqual(len(self.rows_from("_contacts/bob")), 1)

    def test_a_folder_entry_without_a_context_takes_the_ledgers(self):
        row = next(r for r in self.rows_from("acme/_projects/rollout") if "workshop" in r)
        self.assertEqual(cells(row)[1], "`acme-rollout`")

    def test_folder_rows_group_through_the_same_map(self):
        # `acme-rollout` matches the portfolio row by prefix; `acme` is a venture by the map.
        self.assertIn("### Acme · **Acme Rollout** — ", self.audit)
        acme = self.audit[self.audit.index("## Acme — "):]
        self.assertIn("Skriv kvartalsbrevet", acme.split("\n## ")[0])

    # --- the stale note -----------------------------------------------------------------
    def test_a_stale_ledger_gets_one_note_under_its_project(self):
        note = ("*`acme/_projects/rollout/_tasks.yaml` har inte rörts sedan 260801; "
                "mappen har rört sig (senaste daterade fil 261015).*")
        self.assertEqual(self.audit.count(note), 1)
        section = self.audit[self.audit.index("### Acme · **Acme Rollout**"):]
        self.assertLess(section.index(note), section.index("| # |"))

    def test_a_fresh_or_unstamped_ledger_gets_no_note(self):
        self.assertNotIn("`acme/_tasks.yaml` har inte rörts", self.audit)
        self.assertNotIn("`_contacts/bob/_tasks.yaml` har inte rörts", self.audit)
        self.assertIn("1 av mappregistren har inte rörts på mer än 30 dagar", self.audit)
        self.assertIn("1 saknar `last_updated` och kan inte bedömas.", self.audit)

    def test_the_threshold_is_the_stale_days_flag(self):
        wide = cli(self.vault, "--markdown", "--stale-days", "100")
        self.assertNotIn("har inte rörts sedan 260801", wide)

    def test_newest_dated_ignores_a_subfolder_with_its_own_ledger(self):
        # acme/ holds 261020; its rollout subfolder has a ledger of its own and is not entered.
        self.assertEqual(sv.newest_dated(self.vault / "acme", self.vault, TODAY),
                         datetime.date(2026, 10, 20))

    # --- the inbox-only view is the view as it was ---------------------------------------
    def test_inbox_only_is_the_pre_change_view(self):
        old = sv.render_living(self.vault, sv.survey(self.vault, TODAY),
                               sv.all_open(self.vault, TODAY), TODAY)
        self.assertEqual(cli(self.vault, "--markdown", "--inbox-only"), old + "\n")

    def test_inbox_only_is_byte_identical_to_a_vault_without_folder_ledgers(self):
        a = cli(self.vault, "--markdown", "--inbox-only").replace(str(self.vault), "V")
        b = cli(self.bare, "--markdown", "--inbox-only").replace(str(self.bare), "V")
        self.assertEqual(a, b)
        self.assertNotIn("Källa", a)

    def test_a_vault_with_no_open_folder_entry_gets_the_inbox_view(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            base_vault(tmp)
            write(tmp / "bravo" / "_tasks.yaml", ONLY_CLOSED)
            self.assertEqual(cli(tmp, "--markdown"), cli(tmp, "--markdown", "--inbox-only"))
        finally:
            shutil.rmtree(tmp)

    def test_json_rows_carry_their_source(self):
        import json
        states = json.loads(cli(self.vault, "--folders", "all"))
        srcs = {r.get("source") for rows in states.values() for r in rows}
        self.assertEqual(srcs, {None, "acme", "acme/_projects/rollout", "_contacts/bob"})


class StaleByDefault(unittest.TestCase):
    """CR-195 correction: by default only stale ledgers' overdue and P0/P1 rows join."""

    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.vault = Path(cls._tmp.name).resolve() / "vault"
        full_vault(cls.vault)
        cls.full = cli(cls.vault, "--markdown", "--folders", "all")
        cls.default = cli(cls.vault, "--markdown")

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_default_has_fewer_rows_than_all(self):
        self.assertLess(len(body_rows(self.default)), len(body_rows(self.full)))

    def test_default_keeps_every_inbox_row(self):
        inbox = lambda a: [r for r in body_rows(a) if cells(r)[2] == "`_inbox`"]
        self.assertEqual(inbox(self.default), inbox(self.full))

    def test_default_folder_rows_come_only_from_stale_ledgers_and_are_urgent(self):
        for r in body_rows(self.default):
            c = cells(r)
            if c[2] != "`_inbox`":
                self.assertTrue(c[3].startswith("förfallen") or "P0" in r or "P1" in r, r)

    def test_stale_notes_are_kept_in_default(self):
        note = "har inte rörts på mer än"
        self.assertEqual(note in self.default, note in self.full)


if __name__ == "__main__":
    unittest.main()
