#!/usr/bin/env python3
"""Check the skills in core/ and ctf/: frontmatter, links, readmes, agent files and leftover names."""
from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

CORE = Path(__file__).resolve().parent
ROOT = CORE.parent
errors: list[str] = []


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def bad(path: Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT).as_posix()}: {message}")


def body(text: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n\n", "", text, flags=re.S)


names: dict[str, Path] = {}
for skill in sorted([*CORE.glob("skills/*"), *ROOT.glob("ctf/skills/*")]):
    entry = skill / "SKILL.md"
    if not entry.is_file():
        bad(skill, "no SKILL.md")
        continue
    front = re.match(r"\A---\n(.*?)\n---\n", read(entry), re.S)
    if not front:
        bad(entry, "no frontmatter")
        continue
    fields = dict(re.findall(r"^([a-z-]+):[ ]*(.*)$", front[1], re.M))
    if fields.get("name", "").strip("\"'") != skill.name:
        bad(entry, "name does not match the folder")
    if not 1 <= len(fields.get("description", "")) <= 1026:
        bad(entry, "description is missing or over 1024 characters")
    if skill.name in names:
        bad(skill, f"same name as {names[skill.name]}")
    names[skill.name] = skill
    if not (skill / "README.md").is_file():
        bad(skill, "no README.md")
    policy = skill / "agents/openai.yaml"
    hidden = policy.is_file() and "allow_implicit_invocation: false" in read(policy)
    if hidden != (fields.get("disable-model-invocation") == "true"):
        bad(entry, "disable-model-invocation and agents/openai.yaml disagree")

for agent, copy in (("joji-agent", "braindead"), ("comment-sicko", "no-comments")):
    brief = CORE / "skills" / copy / "references" / f"{agent}.md"
    if body(read(CORE / "agents" / f"{agent}.md")) != read(brief):
        bad(brief, "differs from the plugin agent")

LEFTOVER = re.compile(r"poteto|(?<![Uu])pstack|\.cursor/|generalPurpose|setup-jstack|make-bot-ui|orchestrator-executor|solve-challenge")
files = [ROOT / "README.md", *(ROOT / "ctf").glob("*.md"), *(p for p in CORE.rglob("*") if p.is_file() and "node_modules" not in p.parts)]
for path in files:
    if path.suffix not in {".md", ".sh", ".ts", ".py", ".json", ".yaml"} or path == Path(__file__).resolve():
        continue
    text = read(path)
    inside = path.is_relative_to(CORE / "skills")
    if inside and path.name != "README.md" and (found := LEFTOVER.search(text)):
        bad(path, f"leftover name {found[0]!r}")
    if path.suffix != ".md":
        continue
    plain = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
    for target in re.findall(r"\]\(([^)\s]+)\)", plain):
        if re.match(r"[a-z]+:|#", target) or "<" in target:
            continue
        resolved = (path.parent / target.split("#")[0]).resolve()
        if not resolved.exists():
            bad(path, f"broken link {target}")
        elif inside and not resolved.is_relative_to(CORE / "skills"):
            bad(path, f"link leaves the installed skills: {target}")

market = json.loads(read(ROOT / ".claude-plugin/marketplace.json"))
for plugin in market["plugins"]:
    manifest = ROOT / plugin["source"] / ".claude-plugin/plugin.json"
    if json.loads(read(manifest))["name"] != plugin["name"]:
        bad(manifest, "name does not match the marketplace")


def check_modes() -> None:
    """Scripts that people run by path must be executable in git. Windows drops the bit without a word."""
    import subprocess

    listing = subprocess.run(["git", "ls-files", "-s", "core/skills"], cwd=ROOT, capture_output=True, text=True)
    launchers = {"watch-pr", "statechart", "java.ts"}
    for line in listing.stdout.splitlines():
        meta, name = line.split("\t")
        if (name.endswith(".sh") or name.rsplit("/", 1)[-1] in launchers) and not meta.startswith("100755"):
            errors.append(f"{name}: not executable, run git update-index --chmod=+x")


def check_rename() -> None:
    """Rename joji in a copy and back again. The copy must end up as it started."""
    import os
    import shutil
    import subprocess

    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp)
        shutil.copytree(CORE, home / "core", ignore=shutil.ignore_patterns("node_modules"))
        skills = home / "core/skills"
        env = {**os.environ, "HOME": tmp, "USERPROFILE": tmp}

        def rename(name: str) -> None:
            subprocess.run([sys.executable, str(skills / "setup/scripts/rename.py"), name], check=True, env=env, capture_output=True)

        def snapshot() -> dict[str, bytes]:
            return {p.relative_to(home).as_posix(): p.read_bytes().replace(b"\r\n", b"\n") for p in (home / "core").rglob("*") if p.is_file() and p.suffix != ".pyc"}

        before = snapshot()
        rename("bob")
        left = [k for k, v in snapshot().items() if k.endswith(".md") and re.search(rb"(?i)\bjoji\b", v)]
        if left:
            errors.append(f"rename.py left joji in {left}")
        if "name: bob" not in read(home / ".config/jstack/config.md"):
            errors.append("rename.py did not record the new name")
        rename("joji")
        after = snapshot()
        if after != before:
            errors.append(f"renaming there and back changed {sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))}")


check_modes()
check_rename()
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"{len(names)} skills checked")
