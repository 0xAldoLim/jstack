#!/usr/bin/env python3
"""Rename the jstack agent (default: joji) in an installed copy and in the config."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CONFIG = Path.home() / ".config/jstack/config.md"
TEXT = {".md", ".yaml", ".toml"}


def current_name() -> str:
    if CONFIG.is_file():
        found = re.search(r"^name:\s*(\S+)", CONFIG.read_text(encoding="utf-8"), re.M)
        if found:
            return found[1]
    return "joji"


def jstack_files(skills: Path):
    """Yield files of jstack's own skills. Other skills in the folder are left alone."""
    for name in ("braindead", "help", "no-comments", "setup"):
        yield from (p for p in (skills / name).rglob("*") if p.suffix in TEXT and "evals" not in p.parts)
    agent = skills.parent / "agents"
    if (skills.parent / ".claude-plugin/plugin.json").is_file() and agent.is_dir():
        yield from agent.glob("*.md")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("--from", dest="old", help="the name to replace, if the config does not record it")
    parser.add_argument("--skills", type=Path, default=Path(__file__).resolve().parents[2], help="folder that holds the installed skills")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    new, old = args.name.lower(), (args.old or current_name()).lower()
    if not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", new):
        parser.error("use lowercase letters, digits and single hyphens, starting with a letter")
    if not (args.skills / "braindead/SKILL.md").is_file():
        parser.error(f"no jstack install at {args.skills}")
    word = re.compile(rf"(?<![A-Za-z0-9]){re.escape(old)}(?![A-Za-z0-9])", re.I)
    changed = 0
    for path in sorted(jstack_files(args.skills)):
        text = path.read_text(encoding="utf-8")
        result = word.sub(lambda m: new.capitalize() if m[0][0].isupper() else new, text)
        target = path.with_name(word.sub(new, path.name))
        if result == text and target == path:
            continue
        changed += 1
        print(target)
        if not args.dry_run:
            path.write_text(result, encoding="utf-8", newline="\n")
            if target != path:
                path.rename(target)
    if not args.dry_run:
        CONFIG.parent.mkdir(parents=True, exist_ok=True)
        text = CONFIG.read_text(encoding="utf-8") if CONFIG.is_file() else "# jstack config\nname: joji\n"
        if re.search(r"^name:.*$", text, re.M):
            text = re.sub(r"^name:.*$", f"name: {new}", text, count=1, flags=re.M)
        else:
            text = f"name: {new}\n" + text
        CONFIG.write_text(text, encoding="utf-8", newline="\n")
    print(f"{'would change' if args.dry_run else 'changed'} {changed} files: {old} -> {new}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
