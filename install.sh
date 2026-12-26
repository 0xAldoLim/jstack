#!/usr/bin/env sh
set -eu

script_parent=${0%/*}
[ "$script_parent" != "$0" ] || script_parent=.
repo_dir=$(CDPATH= cd -- "$script_parent" && pwd -P)
mode=link
replace=0
dry_run=0
harness=agents
custom_target=
packs=core
# Git Bash turns ln -s into a copy without saying so, so ask for a real copy there.
case $(uname -s) in MINGW*|MSYS*|CYGWIN*) mode=copy ;; esac
for option in "$@"; do
    case "$option" in
        --ctf) packs="core ctf" ;;
        --ctf-only) packs=ctf ;;
        --copy) mode=copy ;;
        --replace) replace=1 ;;
        --dry-run) dry_run=1 ;;
        --harness=*) harness=${option#*=} ;;
        --target=*) custom_target=${option#*=} ;;
        --help|-h)
            printf '%s\n' 'usage: sh install.sh [--ctf|--ctf-only] [--copy] [--replace] [--dry-run] [--harness=agents|codex|claude|opencode|all] [--target=DIR]'
            printf '%s\n' 'Default: jstack without the ctf skills. --ctf adds them. --ctf-only installs just them.'
            printf '%s\n' 'Links each skill into ~/.agents/skills (Codex and most others). Copies on Windows, or with --copy.'
            printf '%s\n' '--harness=claude uses ~/.claude/skills. --harness=all installs into every root. SKILLS_DIR overrides the destination.'
            exit 0 ;;
        --harness|--target)
            printf 'use %s=VALUE (the separate-argument form is ambiguous)\n' "$option" >&2
            exit 2 ;;
        *) printf 'unknown option: %s\n' "$option" >&2; exit 2 ;;
    esac
done

if [ -n "$custom_target" ]; then
    destinations=$custom_target
elif [ -n "${SKILLS_DIR:-}" ]; then
    destinations=$SKILLS_DIR
else
    case $harness in
        agents|codex) destinations="${AGENTS_HOME:-$HOME/.agents}/skills" ;;
        claude) destinations="${CLAUDE_HOME:-$HOME/.claude}/skills" ;;
        opencode) destinations="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills" ;;
        all)
            destinations="${AGENTS_HOME:-$HOME/.agents}/skills
${CLAUDE_HOME:-$HOME/.claude}/skills
${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills" ;;
        *)
            printf 'unknown harness: %s (use agents, codex, claude, opencode or all)\n' "$harness" >&2
            exit 2 ;;
    esac
fi

work=$(mktemp -d "${TMPDIR:-/tmp}/jstack-install.XXXXXX")
trap 'rm -rf "$work"' 0 1 2 15
dest_file=$work/destinations
skill_list=$work/skills
printf '%s\n' "$destinations" > "$dest_file"
for pack in $packs; do
    for skill_file in "$repo_dir/$pack"/skills/*/SKILL.md; do printf '%s\n' "${skill_file%/*}"; done
done > "$skill_list"
if ! grep -q '[^[:space:]]' "$dest_file"; then
    printf '%s\n' 'no destination selected' >&2
    exit 2
fi

# Validate every destination before any mutation. A failed second destination
# must not leave the first partially installed.
while IFS= read -r destination; do
    [ -n "$destination" ] || continue
    resolved=$(realpath -m -- "$destination" 2>/dev/null || printf '%s' "$destination")
    case "$resolved" in
        "$repo_dir"|"$repo_dir/"|"$repo_dir/"*) printf 'destination must be outside the source checkout: %s\n' "$destination" >&2; exit 2 ;;
    esac
    while IFS= read -r skill_dir; do
        target="$destination/${skill_dir##*/}"
        if [ -L "$target" ] && [ "$(readlink "$target")" = "$skill_dir" ] && [ "$mode" = link ]; then continue; fi
        if { [ -e "$target" ] || [ -L "$target" ]; } && [ "$replace" != 1 ]; then
            printf 'existing skill preserved: %s; use --replace for a recoverable backup\n' "$target" >&2
            exit 1
        fi
    done < "$skill_list"
done < "$dest_file"

count=$(wc -l < "$skill_list" | tr -d ' ')
if [ "$dry_run" = 1 ]; then
    printf 'would install %s skills (%s) via %s into:\n' "$count" "$packs" "$mode"
    while IFS= read -r destination; do [ -n "$destination" ] || continue; printf '  %s\n' "$destination"; done < "$dest_file"
    exit 0
fi

while IFS= read -r destination; do
    [ -n "$destination" ] || continue
    mkdir -p "$destination"
    backup_dir="${destination%/}.jstack-backup-$$"
    while IFS= read -r skill_dir; do
        target="$destination/${skill_dir##*/}"
        if [ -L "$target" ] && [ "$(readlink "$target")" = "$skill_dir" ] && [ "$mode" = link ]; then continue; fi
        if [ -e "$target" ] || [ -L "$target" ]; then
            mkdir -p "$backup_dir"
            mv -- "$target" "$backup_dir/"
        fi
        if [ "$mode" = copy ]; then cp -R -- "$skill_dir" "$destination/"; else ln -s -- "$skill_dir" "$target"; fi
    done < "$skill_list"
    printf 'installed %s skills into %s\n' "$count" "$destination"
    [ ! -d "$backup_dir" ] || printf 'old copies moved to %s\n' "$backup_dir"
done < "$dest_file"
printf 'done. start a new session, then run setup.\n'
