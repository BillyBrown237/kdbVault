"""Quality gate of the Project Documentation Standard.

Usage (from the vault root):
  python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "QR Platform"

Exit code 0 when there are no errors. Warnings never fail the gate.
"""
from __future__ import annotations

import argparse
import glob
import os
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True  # keep the vault free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import standard as std  # noqa: E402

# region Constants

WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")
CODE_BLOCK = re.compile(r"```.*?```", re.S)
HEADING = re.compile(r"^#+ (.+)$", re.M)
REQUIREMENT_ROW = re.compile(r"^\|\s*((?:FR|NFR)-\d{3})\s*\|", re.M)
REQUIREMENT_ID = re.compile(r"^(?:FR|NFR)-\d{3}$")
GWT_MARKERS = ("**Given**", "**When**", "**Then**")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
REQUIREMENT_SOURCES = ("PRD", "Brief")
TASKS_SECTION = re.compile(rf"^## {re.escape(std.TASKS_HEADING)}[ \t]*\n(.*?)(?=^## |\Z)", re.S | re.M)
TASK_LINE = re.compile(r"^\s*- \[[ xX]\] \S", re.M)

# endregion


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"{where}: {message}")

    def warn(self, where: str, message: str) -> None:
        self.warnings.append(f"{where}: {message}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", default=".")
    parser.add_argument("--project", required=True)
    args = parser.parse_args()
    vault = os.path.abspath(args.vault)
    name = args.project
    root = std.project_dir(vault, name)
    report = Report()
    meta = std.read_home(vault, name)
    notes = _load_notes(root)
    names = _vault_names(vault)

    _check_home(meta, report)
    _check_required(root, name, meta, report)
    _check_frontmatter(notes, name, report)
    _check_links(notes, names, report)
    _check_duplicates(vault, root, report)
    stories = _check_stories(notes, root, meta, report)
    _check_traceability(notes, name, stories, report)
    _check_adrs(root, name, meta, report)

    for line in report.warnings:
        print(f"WARNING  {line}")
    for line in report.errors:
        print(f"ERROR    {line}")
    print(f"\n{name}: {len(notes)} notes, {len(report.errors)} errors, {len(report.warnings)} warnings")
    print("PASS" if not report.errors else "FAIL")
    return 0 if not report.errors else 1

# region Loading


def _load_notes(root: str) -> dict:
    notes = {}
    for path in glob.glob(os.path.join(root, "**", "*.md"), recursive=True):
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        notes[path] = (text, std.parse_frontmatter(text))
    return notes


def _vault_names(vault: str) -> dict:
    names = {}
    for path in glob.glob(os.path.join(vault, "**", "*.md"), recursive=True):
        names.setdefault(os.path.splitext(os.path.basename(path))[0], path)
    return names


def _rel(path: str) -> str:
    return os.path.basename(path)

# endregion

# region Checks


def _check_home(meta: dict, report: Report) -> None:
    where = "home note"
    if not re.match(r"^[A-Z]{2,5}$", str(meta.get("project_key", ""))):
        report.error(where, "project_key missing or not 2–5 capital letters")
    if meta.get("tier") not in std.TIERS:
        report.error(where, f"tier must be one of {', '.join(std.TIERS)}")
    if meta.get("language") not in std.LANGUAGES:
        report.error(where, f"language must be one of {', '.join(std.LANGUAGES)}")
    if str(meta.get("standard_version", "")) != std.STANDARD_VERSION:
        report.warn(where, f"standard_version is not {std.STANDARD_VERSION}")


def _flags(meta: dict) -> set:
    return {f for f in std.FLAGS if str(meta.get(f, "false")).lower() == "true"}


def _check_required(root: str, name: str, meta: dict, report: Report) -> None:
    for rule in std.required_rules(meta.get("tier", "S"), _flags(meta)):
        folder = os.path.join(root, rule.folder)
        pattern = re.compile(rf"^{re.escape(name)} - {rule.match or re.escape(rule.suffix)}\.md$")
        found = os.path.isdir(folder) and any(pattern.match(f) for f in os.listdir(folder))
        if not found:
            report.error(rule.folder, f"required document missing: '{name} - {rule.suffix}'")


def _check_frontmatter(notes: dict, name: str, report: Report) -> None:
    for path, (_, meta) in notes.items():
        where = _rel(path)
        is_home = _rel(path) == f"{name}.md"
        if meta is None:
            report.error(where, "no YAML frontmatter")
            continue
        note_type = meta.get("type")
        if note_type not in std.VALID_TYPES:
            report.error(where, f"invalid type '{note_type}'")
            continue
        if not is_home and f"[[{name}]]" not in str(meta.get("project", "")):
            report.error(where, f"project must be [[{name}]]")
        created = str(meta.get("created", meta.get("date", "")))
        if not DATE.match(created):
            report.error(where, "created (or date for ADRs) missing or not YYYY-MM-DD")
        if note_type in std.TYPES_WITHOUT_STATUS:
            continue
        allowed = std.STATUSES_BY_TYPE.get(note_type, std.DOCUMENT_STATUSES)
        if meta.get("status") not in allowed:
            report.error(where, f"status '{meta.get('status')}' not in {sorted(allowed)}")


def _check_links(notes: dict, names: dict, report: Report) -> None:
    heading_cache: dict = {}

    def headings(path: str) -> set:
        if path not in heading_cache:
            with open(path, encoding="utf-8") as handle:
                heading_cache[path] = {h.strip() for h in HEADING.findall(handle.read())}
        return heading_cache[path]

    for path, (text, _) in notes.items():
        body = CODE_BLOCK.sub("", text)
        for line in body.splitlines():
            for link in WIKILINK.findall(line):
                target = re.split(r"\\?\|", link)[0]
                note, _, anchor = target.partition("#")
                if "\\|" in link and not line.lstrip().startswith("|"):
                    report.error(_rel(path), f"escaped pipe outside a table: [[{link}]]")
                if note and note not in names:
                    report.error(_rel(path), f"broken link [[{link}]]")
                    continue
                if anchor and anchor not in headings(names[note] if note else path):
                    report.error(_rel(path), f"heading not found for [[{link}]]")


def _check_duplicates(vault: str, root: str, report: Report) -> None:
    counts = Counter(os.path.basename(p) for p in glob.glob(os.path.join(vault, "**", "*.md"), recursive=True))
    for path in glob.glob(os.path.join(root, "**", "*.md"), recursive=True):
        if counts[os.path.basename(path)] > 1:
            report.error(_rel(path), "another note in the vault has the same name")


def _check_stories(notes: dict, root: str, meta: dict, report: Report) -> dict:
    key = meta.get("project_key", "")
    epics_dir = os.path.join(root, "Delivery", "Epics")
    stories = {}
    without_tasks = []
    for path, (text, fm) in notes.items():
        if not fm or fm.get("type") != "story":
            continue
        where = _rel(path)
        stories[fm.get("key", where)] = fm
        for field_name in std.STORY_REQUIRED_FIELDS:
            if field_name not in fm:
                report.error(where, f"missing field '{field_name}'")
        if fm.get("priority") not in std.PRIORITIES:
            report.error(where, f"priority must be one of {sorted(std.PRIORITIES)}")
        if fm.get("story_type") not in std.STORY_TYPES:
            report.error(where, f"story_type must be one of {sorted(std.STORY_TYPES)}")
        try:
            points = int(str(fm.get("points")))
            if points not in std.FIBONACCI_POINTS:
                raise ValueError
            if points > 8 and fm.get("status") in ("Ready", "In progress"):
                report.warn(where, "stories above 8 points should be split before Ready")
        except ValueError:
            report.error(where, "points must be 1, 2, 3, 5, 8 or 13")
        if not all(marker in text for marker in GWT_MARKERS):
            report.error(where, "acceptance criteria need Given/When/Then")
        if "INPUT[inlineSelect(" not in text:
            report.warn(where, "Meta Bind status line missing")
        if not _has_tasks(text):
            without_tasks.append(where)
        epic_file = os.path.join(epics_dir, f"{key}-{fm.get('epic_key', '')}.md")
        if not os.path.exists(epic_file):
            report.error(where, f"epic {key}-{fm.get('epic_key')} not found")
        for req in fm.get("requirements", []) or []:
            if not REQUIREMENT_ID.match(req):
                report.error(where, f"requirement '{req}' is not an FR-/NFR- id")
        if fm.get("status") == "Ready" and "<persona>" in text:
            report.error(where, "story is Ready but still has template placeholders")
    _report_missing_tasks(without_tasks, len(stories), meta, report)
    return stories


def _has_tasks(text: str) -> bool:
    """True when the story has a Tasks section holding at least one written task."""
    section = TASKS_SECTION.search(text)
    return bool(section and TASK_LINE.search(section.group(1)))


def _report_missing_tasks(without_tasks: list, total: int, meta: dict, report: Report) -> None:
    """An error from the standard version that requires tasks; a single warning before it."""
    if not without_tasks:
        return
    required = std.version_tuple(meta.get("standard_version", "")) >= std.version_tuple(std.TASKS_SINCE_VERSION)
    if required:
        for where in sorted(without_tasks):
            report.error(where, "Tasks section missing or without a task")
    else:
        report.warn("stories", f"{len(without_tasks)} of {total} stories have no Tasks section "
                               f"(required from standard version {std.TASKS_SINCE_VERSION})")


def _check_traceability(notes: dict, name: str, stories: dict, report: Report) -> None:
    source = None
    for doc in REQUIREMENT_SOURCES:  # PRD wins over Brief when both exist
        for path, (text, _) in notes.items():
            if _rel(path) == f"{name} - {doc}.md":
                source = (path, text)
                break
        if source:
            break
    if source is None:
        return
    defined = set(REQUIREMENT_ROW.findall(source[1]))
    cited = {req for fm in stories.values() for req in (fm.get("requirements") or [])}
    for req in sorted(defined - cited):
        if stories:
            report.error(_rel(source[0]), f"{req} is not covered by any story")
        else:
            report.warn(_rel(source[0]), f"{req} has no story yet")
    for req in sorted(cited - defined):
        report.error("stories", f"{req} is cited by a story but not defined in {_rel(source[0])}")


def _check_adrs(root: str, name: str, meta: dict, report: Report) -> None:
    folder = os.path.join(root, "Decisions")
    log_path = os.path.join(folder, f"{name} - Decision Log.md")
    if not os.path.exists(log_path):
        return
    with open(log_path, encoding="utf-8") as handle:
        log = handle.read()
    prefix = re.escape(meta["adr_prefix"])
    for file in sorted(os.listdir(folder)):
        if re.match(rf"^{prefix}-\d+ - .+\.md$", file) and f"[[{file[:-3]}" not in log:
            report.error(file, "ADR is not listed in the decision log")

# endregion


if __name__ == "__main__":
    sys.exit(main())
