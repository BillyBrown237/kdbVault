"""Shared rules of the Project Documentation Standard (version 1.3).

Single source of truth for the scripts: which documents each tier needs, valid
types and statuses, and small helpers (frontmatter parsing, placeholders).
Keep in sync with 'Project Documentation Standard.md'.
"""
from __future__ import annotations

import datetime as _dt
import os
import re
from dataclasses import dataclass, field

# region Constants

STANDARD_VERSION = "1.3"
TASKS_SINCE_VERSION = "1.3"  # stories need a Tasks section from this version
TASKS_HEADING = "Tasks"
STANDARD_DIR = os.path.join("Standards", "Project Documentation Standard")
TEMPLATES_DIR = os.path.join(STANDARD_DIR, "Templates")
PROJECTS_DIR = "Projects"
TEMPLATE_PREFIX = "TPL - "
DEFAULT_OWNER = "Aniki"
FIRST_STORY_NUMBER = 101
FIBONACCI_POINTS = {1, 2, 3, 5, 8, 13}
TIERS = ("S", "M", "L")
LANGUAGES = ("en", "fr")
FLAGS = ("personal_data", "public_service", "uptime_promise", "public_api")

DOCUMENT_STATUSES = {"draft", "in-review", "approved", "superseded"}
STATUSES_BY_TYPE = {
    "adr": {"proposed", "accepted", "rejected", "superseded"},
    "project": {"idea", "planning", "active", "paused", "done", "archived"},
    "epic": {"Backlog", "In progress", "Done"},
    "story": {"Backlog", "Ready", "In progress", "In review", "Done", "Dropped"},
}
TYPES_WITHOUT_STATUS = {"backlog", "decision-log", "incident"}
VALID_TYPES = {
    "project", "prfaq", "brief", "prd", "capability-map", "glossary", "design-doc", "adr",
    "decision-log", "slo", "capacity-plan", "threat-model", "dpia", "process", "runbook",
    "template", "standard", "roadmap", "risk-register", "backlog", "epic", "story",
    "checklist", "launch-plan", "incident", "research", "prompt",
}
STORY_REQUIRED_FIELDS = ("key", "title", "epic", "epic_key", "milestone", "story_type",
                         "priority", "points", "requirements", "depends_on", "status")
PRIORITIES = {"Must", "Should", "Could"}
STORY_TYPES = {"story", "enabler", "spike", "bug"}
INVALID_FILENAME_CHARS = r'[\\/:*?"<>|#^\[\]]'

# endregion

# region Document rules


@dataclass(frozen=True)
class DocRule:
    """One project document: where it lives and when it is required."""

    template: str            # template name without the 'TPL - ' prefix
    folder: str              # folder inside the project
    suffix: str              # file name after '<Project> - '
    tiers: frozenset         # tiers that require it
    flags: frozenset = field(default_factory=frozenset)  # flags that also require it
    match: str = ""          # regex for accepted names (legacy aliases); default exact
    item: dict = field(default_factory=dict)  # placeholder values for numbered first items


ALL = frozenset(TIERS)
ML = frozenset({"M", "L"})
L_ONLY = frozenset({"L"})

DOC_RULES = (
    DocRule("PRFAQ", "Strategy", "PRFAQ", L_ONLY),
    DocRule("Brief", "Product", "Brief", frozenset({"S"})),
    DocRule("PRD", "Product", "PRD", ML),
    DocRule("Capability Map", "Product", "Capability Map", L_ONLY),
    DocRule("Glossary", "Product", "Glossary", ALL),
    DocRule("Design Doc", "Design", "DD-001 System Architecture", ML, match=r"DD-001 .+",
            item={"NNN": "001", "TITLE": "System Architecture"}),
    DocRule("Decision Log", "Decisions", "Decision Log", ALL),
    DocRule("SLOs and Error Budgets", "Reliability", "SLOs and Error Budgets", L_ONLY, frozenset({"uptime_promise"})),
    DocRule("Capacity Plan", "Reliability", "Capacity Plan", L_ONLY),
    DocRule("Threat Model", "Security", "Threat Model", L_ONLY, frozenset({"public_service"})),
    DocRule("Data Protection Impact Assessment", "Security", "Data Protection Impact Assessment", L_ONLY, frozenset({"personal_data"})),
    DocRule("Incident Response", "Operations", "Incident Response", ML, frozenset({"uptime_promise"})),
    DocRule("Postmortem Template", "Operations", "Postmortem Template", ML, frozenset({"uptime_promise"})),
    DocRule("Engineering Notes", "Engineering", "Engineering Notes", ML, match=r"Engineering (Notes|Standards)"),
    DocRule("API Style Guide", "Engineering", "API Style Guide", L_ONLY, frozenset({"public_api"})),
    DocRule("Test Strategy", "Engineering", "Test Strategy", ML),
    DocRule("Roadmap", "Delivery", "Roadmap", ML),
    DocRule("Risk Register", "Delivery", "Risk Register", ML),
    DocRule("Backlog", "Delivery", "Backlog", ALL),
    DocRule("Production Readiness Review", "Launch", "Production Readiness Review", ALL),
    DocRule("Launch Plan", "Launch", "Launch Plan", L_ONLY, match=r"(M\d+ )?Launch Plan"),
)
EXTRA_FOLDERS = (os.path.join("Delivery", "Epics"), os.path.join("Delivery", "Stories"),
                 os.path.join("Operations", "Runbooks"), os.path.join("Operations", "Incidents"))


def required_rules(tier: str, flags: set[str]) -> list[DocRule]:
    """Rules that apply to a project with this tier and these flags."""
    return [r for r in DOC_RULES if tier in r.tiers or (r.flags & set(flags))]

# endregion

# region Helpers


def today() -> str:
    return _dt.date.today().isoformat()


def version_tuple(text: object) -> tuple:
    """'1.3' -> (1, 3); anything unreadable counts as the oldest version."""
    try:
        return tuple(int(part) for part in str(text).strip().split("."))
    except ValueError:
        return (0,)


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def safe_title(text: str) -> str:
    cleaned = re.sub(INVALID_FILENAME_CHARS, "", text).strip()
    if not cleaned:
        raise ValueError("Title is empty after removing characters not allowed in note names.")
    return cleaned


def fill(text: str, values: dict) -> str:
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", str(value))
    return text


def read_template(vault: str, name: str) -> str:
    path = os.path.join(vault, TEMPLATES_DIR, f"{TEMPLATE_PREFIX}{name}.md")
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def parse_frontmatter(text: str) -> dict | None:
    """Minimal YAML frontmatter reader (scalars, inline lists, block lists)."""
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end < 0:
        return None
    data: dict = {}
    current = None
    for raw in text[3:end].splitlines():
        if not raw.strip():
            continue
        if raw.startswith(("- ", "  - ")) and current is not None:
            data.setdefault(current, [])
            if isinstance(data[current], list):
                data[current].append(_unquote(raw.strip()[2:].strip()))
            continue
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", raw)
        if not match:
            continue
        current, value = match.group(1), match.group(2).strip()
        if value == "":
            data[current] = []
        elif value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            data[current] = [_unquote(v.strip()) for v in inner.split(",")] if inner else []
        else:
            data[current] = _unquote(value)
    return data


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


def project_dir(vault: str, name: str) -> str:
    return os.path.join(vault, PROJECTS_DIR, name)


def read_home(vault: str, name: str) -> dict:
    path = os.path.join(project_dir(vault, name), f"{name}.md")
    if not os.path.isfile(path):
        raise SystemExit(f"Project home note not found: {path}")
    with open(path, encoding="utf-8") as handle:
        meta = parse_frontmatter(handle.read()) or {}
    meta.setdefault("adr_prefix", f"{meta.get('project_key', 'X')}-ADR")
    meta.setdefault("owner", DEFAULT_OWNER)
    return meta

# endregion
