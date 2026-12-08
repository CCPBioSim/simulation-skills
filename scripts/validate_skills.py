#!/usr/bin/env python3
"""Repository-level checks for skills. Standard library only; Python 3.10+.

For every skills/<name>/SKILL.md:
  - YAML frontmatter exists with `name` and `description`
  - `name` equals the folder name and is lowercase letters, digits, hyphens (<= 64 chars)
  - `description` is non-empty and <= 1024 characters
  - the file is <= 300 lines (repository guideline)
For every Markdown file in the repo (excluding template/): relative links resolve.

Exit status is non-zero if anything fails. Run from anywhere:
    python3 scripts/validate_skills.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_LINES = 300
MAX_DESC = 1024
errors: list[str] = []


def err(path: Path, msg: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


def parse_frontmatter(text: str):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None
    fm, key = {}, None
    for line in lines[1:end]:
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            key, val = m.group(1), m.group(2).strip()
            fm[key] = "" if val in (">", "|", ">-", "|-") else val.strip("\"'")
        elif key and line.strip():
            fm[key] = (fm[key] + " " + line.strip()).strip()
    return fm


def check_skill(skill_md: Path) -> None:
    text = skill_md.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    if fm is None:
        err(skill_md, "missing or unterminated YAML frontmatter")
        return
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        err(skill_md, "frontmatter has no `name`")
    else:
        if name != skill_md.parent.name:
            err(skill_md, f"name '{name}' does not match folder '{skill_md.parent.name}'")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            err(skill_md, f"name '{name}' must be lowercase-hyphenated, <= 64 chars")
    if not desc:
        err(skill_md, "frontmatter has no `description`")
    elif len(desc) > MAX_DESC:
        err(skill_md, f"description is {len(desc)} chars (limit {MAX_DESC})")
    n = len(text.splitlines())
    if n > MAX_LINES:
        err(skill_md, f"{n} lines (guideline {MAX_LINES})")


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def check_links(md: Path) -> None:
    for target in re.findall(r"\]\(([^)\s]+)\)", strip_code(md.read_text(encoding="utf-8"))):
        if re.match(r"^(https?:|mailto:|#)", target):
            continue
        path = target.split("#", 1)[0]
        if path and not (md.parent / path).resolve().exists():
            err(md, f"broken relative link: {target}")


def main() -> int:
    skills = sorted((ROOT / "skills").glob("*/"))
    skills = [s for s in skills if s.is_dir()]
    for s in skills:
        if not (s / "SKILL.md").exists():
            err(s / "SKILL.md", "missing SKILL.md")
        else:
            check_skill(s / "SKILL.md")
    for md in ROOT.rglob("*.md"):
        rel = md.relative_to(ROOT).parts
        if rel[0] in {"template", ".git", "node_modules"}:
            continue
        check_links(md)
    print(f"checked {len(skills)} skills")
    for e in errors:
        print("FAIL", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
