"""Create a project (or raise its tier) following the Project Documentation Standard.

Usage (from the vault root):
  python3 "Standards/Project Documentation Standard/scripts/scaffold_project.py" \
      --name "My App" --key MYA --tier M --language fr --flags personal_data public_service \
      --description "One sentence: what it is and who it's for."

Re-running on an existing project with a higher tier or new flags only adds missing documents.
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

KEY_PATTERN = r"^[A-Z]{2,5}$"
HOME_STATUS = "planning"

# endregion


def main() -> int:
    args = _parse_args()
    vault = os.path.abspath(args.vault)
    if not os.path.isdir(os.path.join(vault, std.TEMPLATES_DIR)):
        raise SystemExit(f"Templates not found under {vault}; run from the vault root or pass --vault.")
    if not re.match(KEY_PATTERN, args.key):
        raise SystemExit("--key must be 2 to 5 capital letters, e.g. QRP.")
    name = std.safe_title(args.name)
    root = std.project_dir(vault, name)
    _check_key_unique(vault, name, args.key)

    values = {
        "Project": name, "KEY": args.key, "ADR": args.adr_prefix or f"{args.key}-ADR",
        "owner": args.owner, "date": std.today(), "tag": std.slug(name),
    }
    created = []
    rules = std.required_rules(args.tier, set(args.flags))
    folders = {r.folder for r in rules}
    extra = [f for f in std.EXTRA_FOLDERS if f.split(os.sep)[0] in folders]
    for folder in folders | set(extra):
        os.makedirs(os.path.join(root, folder), exist_ok=True)
    for rule in rules:
        path = os.path.join(root, rule.folder, f"{name} - {rule.suffix}.md")
        if _exists(root, rule, name):
            continue
        body = std.fill(std.read_template(vault, rule.template), {**values, **rule.item})
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(body)
        created.append(os.path.relpath(path, vault))

    home = os.path.join(root, f"{name}.md")
    if not os.path.exists(home):
        with open(home, "w", encoding="utf-8") as handle:
            handle.write(_home_note(name, args, values, rules))
        created.append(os.path.relpath(home, vault))
    else:
        _update_home(home, name, args, [c for c in created])
        if args.tier != "S" and any(c.endswith(" - PRD.md") for c in created):
            print("Note: the PRD replaces the Brief. Move its content into the PRD, then archive the Brief.")

    print(f"Project: {name} (tier {args.tier}, key {args.key})")
    print("Created:" if created else "Nothing to create; project already complete for this tier.")
    for path in created:
        print(f"  {path}")
    return 0


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", default=".")
    parser.add_argument("--name", required=True)
    parser.add_argument("--key", required=True)
    parser.add_argument("--tier", required=True, choices=std.TIERS)
    parser.add_argument("--language", default="en", choices=std.LANGUAGES)
    parser.add_argument("--flags", nargs="*", default=[], choices=std.FLAGS)
    parser.add_argument("--owner", default=std.DEFAULT_OWNER)
    parser.add_argument("--adr-prefix", default="")
    parser.add_argument("--description", default="")
    return parser.parse_args()


def _exists(root: str, rule: std.DocRule, name: str) -> bool:
    folder = os.path.join(root, rule.folder)
    pattern = re.compile(rf"^{re.escape(name)} - {rule.match or re.escape(rule.suffix)}\.md$")
    return any(pattern.match(f) for f in os.listdir(folder)) if os.path.isdir(folder) else False


def _check_key_unique(vault: str, name: str, key: str) -> None:
    projects = os.path.join(vault, std.PROJECTS_DIR)
    for other in os.listdir(projects):
        home = os.path.join(projects, other, f"{other}.md")
        if other == name or not os.path.isfile(home):
            continue
        with open(home, encoding="utf-8") as handle:
            meta = std.parse_frontmatter(handle.read()) or {}
        if meta.get("project_key") == key:
            raise SystemExit(f"Key {key} is already used by project '{other}'.")


def _home_note(name: str, args, values: dict, rules: list) -> str:
    flags = "\n".join(f"{f}: {'true' if f in args.flags else 'false'}" for f in std.FLAGS)
    rows = "\n".join(f"| {r.folder} | [[{name} - {r.suffix}\\|{r.suffix}]] | Draft |" for r in rules)
    description = args.description or "%% One or two sentences: what it is and who it's for. %%"
    return f"""---
type: project
status: {HOME_STATUS}
project_key: {args.key}
adr_prefix: {values['ADR']}
tier: {args.tier}
language: {args.language}
standard_version: {std.STANDARD_VERSION}
{flags}
owner: {args.owner}
created: {values['date']}
updated: {values['date']}
tags: [project, {values['tag']}]
---
# {name}

{description}

**Tier:** {args.tier} · **Key:** {args.key} · **Language:** {args.language} · Documented per the [[Project Documentation Standard]].

## Document index

| Area | Document | Status |
| --- | --- | --- |
{rows}

## Tasks

- [ ] Write the {'Brief' if args.tier == 'S' else 'PRD'} from what is known; put unknowns in Open questions
- [ ] Record the first decisions as ADRs
- [ ] Create epics and stories for the first milestone
- [ ] Run the validator: `python3 "Standards/Project Documentation Standard/scripts/validate_project.py" --project "{name}"`
"""


def _update_home(home: str, name: str, args, created: list) -> None:
    """Record the new tier and flags, and add newly created documents to the index."""
    with open(home, encoding="utf-8") as handle:
        text = handle.read()
    text = re.sub(r"^tier: .*$", f"tier: {args.tier}", text, count=1, flags=re.M)
    text = re.sub(r"\*\*Tier:\*\* [SML]", f"**Tier:** {args.tier}", text, count=1)
    for flag in args.flags:
        text = re.sub(rf"^{flag}: .*$", f"{flag}: true", text, count=1, flags=re.M)
    rows = []
    for rel in created:
        parts = rel.replace("\\", "/").split("/")
        suffix = os.path.splitext(parts[-1])[0][len(name) + 3:]
        rows.append(f"| {parts[-2]} | [[{name} - {suffix}\\|{suffix}]] | Draft |")
    index = text.find("## Document index")
    if rows and index >= 0:
        end = text.find("\n\n", text.find("| --- |", index))
        end = len(text) if end < 0 else end
        text = text[:end] + "\n" + "\n".join(rows) + text[end:]
    with open(home, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    sys.exit(main())
