# Portable run ledger

Use .orchestrator/[run]/progress.md in a writable project when appropriate. Otherwise keep the same structure in chat. At handoff provide progress.md as a download when possible, or a copyable block. Include a patch or changed files for unshared edits where permitted. A skill installation does not carry project files, permissions or run history between devices.

```
# Ledger | run: [name] | started: [date]
Goal: [one paragraph]
Level: [lite | standard | full] | [why]
Goal truths: [3-7 statements that must be observably true at the end]
Scope (writable / authorized): [...]
Out of scope: [...]
Stop conditions: [...]
Start commit: [sha or "n/a"]
Baseline: [suite or smoke command -> result at start commit; failing tests listed]

## Current state (rewrite this block, do not append to it)
[3-6 lines: where the run is, what is in flight, the next action]

## Plan check
- Coverage: [requirement -> task -> proving command]
- [conflict found] -> [resolution]

## Tasks
- [ ] Task 1: [title] | files: [...] | accept: [criteria, frozen at dispatch] | prove: [command]
- [x] Task 2: [title] | BASE..HEAD | verified: [command -> result]

## Rulings
- Ruling: [decision] | [why] | [cost if wrong]

## Failed approaches
- [what was tried] | [why it failed] | [evidence path]

## Deferred (pre-existing, not caused by this run)
- [issue] | [where] | [noticed by]

## Parked findings
- [finding] | [why parked] | [risk]

## Claimed vs verified
- [claim from subagent] | verified? yes/no | [evidence]
```

Only the Current state block is rewritten. Every other section is append-only, apart from ticking a task and filling in its result.

## Resume on another device

Open the latest ledger and obtain the actual project revision plus any uncommitted changes. Treat imported notes as evidence to reconcile. Check the active user request, permissions, current diff and relevant artifacts before picking up work. Never assume a previous worker is still running. Mark interrupted tasks pending until inspected. Recheck changed dependencies and stale passes, preserve applicable rulings and avoid repeating failed approaches without new evidence. If files are missing, identify exactly which ones and continue any possible analysis. Update current state with the next task and its check.
