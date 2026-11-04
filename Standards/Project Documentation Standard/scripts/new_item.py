"""Add a numbered item to a project: adr, dd, epic, story, runbook, incident.

Allocates the next number from what exists on disk, fills the template, and keeps
the decision log in sync. Never reuses or renumbers.

Examples (from the vault root):
  python3 ".../new_item.py" --project "QR Platform" adr --title "Use Valkey instead of Redis"
  python3 ".../new_item.py" --project "QR Platform" dd --title "Bulk Creation"
  python3 ".../new_item.py" --project "QR Platform" epic --title "Bulk tools" --milestone M3
  python3 ".../new_item.py" --project "QR Platform" story --epic E20 --title "Upload a CSV"
  python3 ".../new_item.py" --project "QR Platform" runbook --title "Email Delivery Failing"
  python3 ".../new_item.py" --project "QR Platform" incident --title "Redirects slow"
"""
from __future__ import annotations

import argparse
import os
import re
import sys

sys.dont_write_bytecode = True  # keep the vault free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import standard as std  # noqa: E402

# region Constants

THREE_DIGITS = "{:03d}"
TWO_DIGITS = "{:02d}"
DECISION_LOG_ROW = "| [[{file}\\|ADR-{num}]] | {title} | proposed |\n"
INCIDENT_BODY = """---
type: incident
project: "[[{project}]]"
severity: SEV-?
created: {date}
tags: [{tag}, incident]
---
# {date} - {title}

| | |
| --- | --- |
| **Severity** | SEV-? |
| **Started** | |
| **Ended** | |
| **Process** | [[{project} - Incident Response]] |

## Symptoms

## Timeline (UTC)

| Time | Event |
| --- | --- |
| | |

## Actions taken

## Follow-ups
"""

# endregion


def main() -> int:
    args = _parse_args()
    vault = os.path.abspath(args.vault)
    name = args.project
    root = std.project_dir(vault, name)
    meta = std.read_home(vault, name)
    title = std.safe_title(args.title)
    base = {"Project": name, "KEY": meta.get("project_key", ""), "owner": meta.get("owner", std.DEFAULT_OWNER),
            "date": std.today(), "tag": std.slug(name), "TITLE": title}
    handler = {"adr": _adr, "dd": _dd, "epic": _epic, "story": _story,
               "runbook": _runbook, "incident": _incident}[args.kind]
    path = handler(vault, root, name, meta, base, args)
    print(os.path.relpath(path, vault))
    return 0


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", default=".")
    parser.add_argument("--project", required=True)
    sub = parser.add_subparsers(dest="kind", required=True)
    for kind in ("adr", "dd", "runbook", "incident"):
        sub.add_parser(kind).add_argument("--title", required=True)
    epic = sub.add_parser("epic")
    epic.add_argument("--title", required=True)
    epic.add_argument("--milestone", required=True)
    story = sub.add_parser("story")
    story.add_argument("--title", required=True)
    story.add_argument("--epic", required=True, help="Epic number like E01")
    story.add_argument("--milestone", default="")
    return parser.parse_args()


def _next(folder: str, pattern: str, start: int = 1) -> int:
    numbers = [int(m.group(1)) for f in (os.listdir(folder) if os.path.isdir(folder) else [])
               if (m := re.match(pattern, f))]
    return max(numbers + [start - 1]) + 1


def _write(path: str, text: str) -> str:
    if os.path.exists(path):
        raise SystemExit(f"Refusing to overwrite {path}")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def _adr(vault, root, name, meta, base, args):
    prefix = meta["adr_prefix"]
    folder = os.path.join(root, "Decisions")
    num = THREE_DIGITS.format(_next(folder, rf"^{re.escape(prefix)}-(\d+) - "))
    file = f"{prefix}-{num} - {base['TITLE']}"
    path = _write(os.path.join(folder, f"{file}.md"),
                  std.fill(std.read_template(vault, "ADR"), {**base, "NNN": num}))
    log = os.path.join(folder, f"{name} - Decision Log.md")
    if os.path.exists(log):
        with open(log, encoding="utf-8") as handle:
            text = handle.read()
        if not text.endswith("\n"):
            text += "\n"
        with open(log, "w", encoding="utf-8") as handle:
            handle.write(text + DECISION_LOG_ROW.format(file=file, num=num, title=base["TITLE"]))
    return path


def _dd(vault, root, name, meta, base, args):
    folder = os.path.join(root, "Design")
    num = THREE_DIGITS.format(_next(folder, rf"^{re.escape(name)} - DD-(\d+) "))
    return _write(os.path.join(folder, f"{name} - DD-{num} {base['TITLE']}.md"),
                  std.fill(std.read_template(vault, "Design Doc"), {**base, "NNN": num}))


def _epic(vault, root, name, meta, base, args):
    folder = os.path.join(root, "Delivery", "Epics")
    key = base["KEY"]
    num = TWO_DIGITS.format(_next(folder, rf"^{re.escape(key)}-E(\d+)\.md$"))
    return _write(os.path.join(folder, f"{key}-E{num}.md"),
                  std.fill(std.read_template(vault, "Epic"), {**base, "NN": num, "MILESTONE": args.milestone}))


def _story(vault, root, name, meta, base, args):
    key = base["KEY"]
    epic_num = args.epic.upper().lstrip("E")
    epic_path = os.path.join(root, "Delivery", "Epics", f"{key}-E{epic_num}.md")
    if not os.path.exists(epic_path):
        raise SystemExit(f"Epic {key}-E{epic_num} does not exist; create it first.")
    milestone = args.milestone
    if not milestone:
        with open(epic_path, encoding="utf-8") as handle:
            milestone = (std.parse_frontmatter(handle.read()) or {}).get("milestone", "")
    folder = os.path.join(root, "Delivery", "Stories")
    num = THREE_DIGITS.format(_next(folder, rf"^{re.escape(key)}-(\d+)\.md$", std.FIRST_STORY_NUMBER))
    return _write(os.path.join(folder, f"{key}-{num}.md"),
                  std.fill(std.read_template(vault, "Story"),
                           {**base, "NNN": num, "NN": epic_num, "MILESTONE": milestone}))


def _runbook(vault, root, name, meta, base, args):
    folder = os.path.join(root, "Operations", "Runbooks")
    num = THREE_DIGITS.format(_next(folder, rf"^{re.escape(name)} - RB-(\d+) "))
    return _write(os.path.join(folder, f"{name} - RB-{num} {base['TITLE']}.md"),
                  std.fill(std.read_template(vault, "Runbook"), {**base, "NNN": num}))


def _incident(vault, root, name, meta, base, args):
    folder = os.path.join(root, "Operations", "Incidents")
    body = INCIDENT_BODY.format(project=name, date=base["date"], tag=base["tag"], title=base["TITLE"])
    return _write(os.path.join(folder, f"{name} - {base['date']} - {base['TITLE']}.md"), body)


if __name__ == "__main__":
    sys.exit(main())
