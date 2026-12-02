#!/usr/bin/env python3
"""CR-089: the skills say what the contract says, in the contract's words.

    python3 scripts/check-terms.py

Checks, each printing [OK] or [DRIFT] lines like check-ecosystem-alignment.sh:

1. Subcommands. Every declared subcommand of a user-invocable skill has a heading in
   that skill's `## Subcommands` section, and every heading there names a declared
   subcommand or alias. This is the link nothing checked before: the contract listed six
   /ops subcommands while the skill documented nine, and the landing page published the
   contract's list.

2. Argument-hints (CR-193). The `argument-hint:` in each SKILL.md front matter is what the user
   sees while typing the command. Every word it offers as a subcommand is declared, and every
   declared subcommand except `help` is offered. A skill whose only subcommand is `help` takes
   input, not subcommands, and its hint is not checked.

3. Terms. No `avoid:` phrase from `terms:` appears in skill prose, the README or the
   skills comparison. Fenced code and inline code are skipped - a quoted identifier is not
   prose - and so are the CHANGELOG and docs/proposals/, which record history.

Exit status is 1 when anything drifted.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PROSE = [ROOT / "README.md", ROOT / "docs" / "SKILLS-COMPARISON.md"]


def contract():
    return yaml.safe_load((ROOT / "ecosystem.yaml").read_text(encoding="utf-8"))


def subcommand_section(text):
    """The `### ` lines of the `## Subcommands` (or `## Commands`) section, ignoring
    fenced code - an example output inside the section may itself contain `## `."""
    lines, inside, fenced, seen = [], False, False, False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith("## "):
            if re.match(r"## (?:SUBCOMMANDS|Subcommands|Commands)\b", line):
                inside, seen = True, True
                continue
            inside = False
        elif inside and line.startswith("### "):
            lines.append(line)
    return "\n".join(lines) if seen else None


def heading_name(line, skill):
    """`### 2. `/ops check <folder>` -- ...` -> 'check'. None for the default heading."""
    m = re.search(r"`([^`]+)`", line)
    if not m:
        return None
    words = m.group(1).split()
    if words and words[0] == f"/{skill}":
        words = words[1:]
    kept = []
    for w in words:
        if w[0] in "<[\"'" or w == "or":
            break
        kept.append(w)
    return " ".join(kept) or None


def check_subcommands(doc):
    drift = 0
    for s in doc["skills"]["user_invocable"]:
        name = s["name"]
        declared = set(s.get("subcommands") or [])
        aliases = set((s.get("aliases") or {}).keys())
        path = ROOT / "skills" / name / "SKILL.md"
        if not path.exists():
            print(f"[DRIFT] subcommands /{name}: declared in the contract, no skills/{name}/SKILL.md")
            drift += 1
            continue
        section = subcommand_section(path.read_text(encoding="utf-8"))
        if section is None:
            print(f"[DRIFT] subcommands /{name}: SKILL.md has no '## Subcommands' section")
            drift += 1
            continue
        found = set()
        for line in section.splitlines():
            if line.startswith("###"):
                h = heading_name(line, name)
                if h:
                    found.add(h)
        known = declared | aliases
        undeclared = sorted(h for h in found
                            if h not in known and not any(h.startswith(k + " ") for k in known))
        missing = sorted(d for d in declared
                         if d not in found and not any(f.startswith(d + " ") for f in found))
        if undeclared or missing:
            drift += 1
            parts = []
            if missing:
                parts.append("declared, no heading: " + ", ".join(missing))
            if undeclared:
                parts.append("heading, not declared: " + ", ".join(undeclared))
            print(f"[DRIFT] subcommands /{name}: " + "; ".join(parts))
        else:
            print(f"[OK] subcommands /{name}: {len(declared)} declared, all documented")
    return drift


def argument_hint(text):
    """The `argument-hint:` value from a SKILL.md front matter, or None."""
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    if not m:
        return None
    h = re.search(r"^argument-hint:\s*(.*)$", m.group(1), re.M)
    return h.group(1).strip() if h else None


def hint_alternatives(hint):
    """The alternatives a hint offers, as word lists. Brackets nested inside the outer group are
    arguments (`process <content>`, `triage [refresh|status]`) and are dropped; a complete
    `<placeholder>` is an argument too. Free text (a comma, or more than three words) is input."""
    kept, depth = [], 0
    for ch in hint:
        if ch in "[<":
            depth += 1
            if depth > 1:
                continue
        elif ch in "]>":
            depth -= 1
            if depth >= 1:
                continue
        elif depth > 1:
            continue
        kept.append(ch)
    text = "".join(kept)
    if "subcommand:" in text:
        text = text.split("subcommand:", 1)[1]
    alts = []
    for alt in text.split("|"):
        alt = re.sub(r"<[^<>]*>", " ", alt)
        words = re.findall(r"[^\s\[\]<>]+", alt)
        if not words or "," in alt or len(words) > 3:
            continue
        alts.append(words)
    return alts


def check_hints(doc):
    drift = 0
    for s in doc["skills"]["user_invocable"]:
        name = s["name"]
        declared = list(s.get("subcommands") or [])
        known = declared + list((s.get("aliases") or {}).keys())
        if set(declared) <= {"help"}:
            continue
        path = ROOT / "skills" / name / "SKILL.md"
        hint = argument_hint(path.read_text(encoding="utf-8")) if path.exists() else None
        if hint is None:
            print(f"[DRIFT] argument-hint /{name}: none in SKILL.md front matter")
            drift += 1
            continue
        offered, undeclared = set(), []
        for words in hint_alternatives(hint):
            match = max((k for k in known if words[:len(k.split())] == k.split()),
                        key=lambda k: len(k.split()), default=None)
            if match:
                offered.add(match)
            else:
                undeclared.append(words[0])
        missing = [d for d in declared if d != "help" and d not in offered]
        if undeclared or missing:
            drift += 1
            parts = []
            if undeclared:
                parts.append("offered, not declared: " + ", ".join(undeclared))
            if missing:
                parts.append("declared, not offered: " + ", ".join(missing))
            print(f"[DRIFT] argument-hint /{name}: " + "; ".join(parts))
        else:
            print(f"[OK] argument-hint /{name}: matches {len(declared)} declared")
    return drift


def prose_lines_from(text):
    """Yield (line number, text) outside fenced code, with inline code removed."""
    fenced = False
    for i, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            yield i, re.sub(r"`[^`]*`", "", line)


def prose_lines(path):
    return prose_lines_from(path.read_text(encoding="utf-8"))


def check_terms(doc):
    phrases = []
    for t in doc.get("terms") or []:
        for a in t.get("avoid") or []:
            phrases.append((t["id"], a, re.compile(rf"(?<![\w-]){re.escape(a)}(?![\w-])", re.I)))
    files = sorted((ROOT / "skills").rglob("*.md")) + [p for p in PROSE if p.exists()]
    hits = []
    for f in files:
        for n, text in prose_lines(f):
            for tid, a, rx in phrases:
                if rx.search(text):
                    hits.append(f"{f.relative_to(ROOT)}:{n}: '{a}' -> use the term '{tid}'")
    if hits:
        print(f"[DRIFT] terms: {len(hits)} use(s) of a phrase declared in `avoid:`")
        for h in hits[:40]:
            print(f"        {h}")
        if len(hits) > 40:
            print(f"        ... and {len(hits) - 40} more")
        return 1
    print(f"[OK] terms: {len(phrases)} avoided phrases, none in {len(files)} files")
    return 0


# Commands removed in 1.81.0 (CR-089). Unlike the avoid: phrases these are wrong in code blocks,
# comments and config too -- a removed command in an example is still an instruction. Lines that
# say the name changed ("was", "removed", "renamed", "is now") are history and allowed.
RETIRED = ["/ops brief", "/ops lint", "/ops sweep", "/ops projects", "/outbox archive",
           "/inbox process", "/insights normalize", "/tasks show", "/daily-dashboard"]
HISTORY = re.compile(r"\b(was|removed|renamed|is now|retired|left the suite)\b", re.I)


def check_retired():
    files = [p for p in sorted((ROOT / "skills").rglob("*"))
             if p.suffix in (".md", ".yaml", ".py") and p.is_file()] + [p for p in PROSE if p.exists()]
    hits = []
    for f in files:
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for cmd in RETIRED:
                if re.search(rf"{re.escape(cmd)}(?![\w-])", line) and not HISTORY.search(line):
                    hits.append(f"{f.relative_to(ROOT)}:{n}: '{cmd}'")
    if hits:
        print(f"[DRIFT] retired commands: {len(hits)} use(s) outside a rename note")
        for h in hits[:40]:
            print(f"        {h}")
        return 1
    print(f"[OK] retired commands: none of {len(RETIRED)} in {len(files)} files")
    return 0


# CR-171: a vault's own file names are DATA. `identifier_language` has said since CR-049
# that a word a person reads lives in a settings file so that changing it is a settings
# change -- and two display filenames leaked into the suite AFTER that rule shipped: a
# triage document in a skip-list in code, and a generated view asserted as contract text in
# a test. A vault working in another language could not rename either without editing this
# repository. The names live in `view_files` in ops-config/base.yaml and the vault's config
# chain; SETTINGS is where they are allowed to appear, and nowhere else.
SETTINGS = ("skills/ops-config/base.yaml",)


def view_file_names():
    import yaml
    f = ROOT / "skills" / "ops-config" / "base.yaml"
    d = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    return {str(v) for v in (d.get("view_files") or {}).values() if v}


def check_view_literals():
    """No vault-local display filename as a literal in skill code, skill prose or a test."""
    names = view_file_names()
    if not names:
        print("[OK] view filenames: none declared, nothing to check")
        return 0
    files = [p for p in sorted((ROOT / "skills").rglob("*"))
             if p.is_file() and p.suffix in (".md", ".py", ".yaml")]
    files += [p for p in sorted((ROOT / "tests").glob("*.py"))]
    files += [p for p in sorted((ROOT / "scripts").glob("*.py")) if p.name != "check-terms.py"]
    files += [p for p in PROSE if p.exists()]
    hits = []
    for f in files:
        if str(f.relative_to(ROOT)) in SETTINGS:
            continue
        try:
            lines = f.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for n, line in enumerate(lines, 1):
            for name in names:
                if name in line:
                    hits.append(f"{f.relative_to(ROOT)}:{n}: '{name}' -- read it from `view_files`")
    if hits:
        print(f"[DRIFT] view filenames: {len(hits)} literal(s) outside settings (CR-171)")
        for h in hits[:40]:
            print(f"        {h}")
        return 1
    print(f"[OK] view filenames: {len(names)} declared, none literal in {len(files)} files")
    return 0


def main():
    doc = contract()
    drift = (check_subcommands(doc) + check_hints(doc) + check_terms(doc) + check_retired()
             + check_view_literals())
    return 1 if drift else 0


if __name__ == "__main__":
    sys.exit(main())
