---
name: setup
description: Configure which models jstack uses per role, at what reasoning budget, and what name it goes by. Detects your available models and writes one config file that overrides the skill defaults. Use for /setup, "configure jstack models", "jstack budget", or changing jstack's name or model choices.
---

# Setup jstack

Write `~/.config/jstack/config.md`, which sets jstack's name and its model per role. Every harness on the machine shares the file, with one section each.

## Steps

### 1. Detect available models

Enumerate the models and reasoning levels you can pass to a subagent in this session. That is the dependable source. If you cannot detect any, ask the user to paste the ones they have access to. Never write a model you have not confirmed is available. The alias `inherit-parent` is always valid even though it is not a detected model.

### 2. Load current state

The default role-to-model mapping is the shape shown in step 5 below. If `~/.config/jstack/config.md` already exists, read it and treat its `name:` line, and the `# budget` line and role values in your harness's section, as the current choices. Otherwise start from those defaults. Drop a line whose role is not in step 5, and tell the user.

### 3. Budget, map, and confirm

**(a) Ask for a budget.** Prefer a multiple-choice question over free text. Offer these three options with these exact labels, and name the current budget when the file records one. With no file, say that `large` matches the skill defaults.

- `large — xhigh reasoning`
- `medium — high reasoning`
- `small — medium reasoning`

**(b) Apply it.** Build the working table from the skill defaults, and on a re-run keep any role the user changed. Each role has a target level, which is its default's level moved by the budget. `large` keeps it, `medium` lowers it one step, and `small` lowers it two steps, on the ladder `xhigh` > `high` > `medium` > `low`. No role runs above `xhigh`, and a target at the bottom of the ladder stays there. If the harness does not offer the target level for that model, use its highest level at or below the target. `inherit-parent` does not change.

**(c) Show the roles and confirm.** Show the name and every role with its model, marking any model not in the detected set as needing a choice. Ask whether to accept as-is or change something, offering the detected models at `xhigh` or below plus `inherit-parent` (this role runs on the parent chat model) as the options. For panel roles (arena runners, interrogate reviewers) the value is a list, and one subagent runs per entry, so the list length sets the count and the cost. `arena cross-judge pool` is also a list, but Arena runs one judge, so order it by preference. `swarm workers` is the default model for every worker unless a race or comparison assigns another model per arm.

If the user has nothing to change, these are the only two questions. Don't walk them through each role.

### 4. Validate

Every model written must be in the detected set and at `xhigh` or below. `inherit-parent` always passes. If a chosen model is not available, stop and ask again.

### 5. Write the config

Write `~/.config/jstack/config.md` with the `name:` line and one section per harness. Replace your own harness's section whole so re-runs stay idempotent, and leave the other sections as they are. In a harness that is neither of these, add a section with its name and start every role at `inherit-parent`. Shape:

```
# jstack config. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` as a value: the role runs on the parent chat model.
name: joji

## claude code
# budget: large (xhigh)
feature, refactoring: opus xhigh
bug-fix: opus xhigh
perf-issue: opus xhigh
hillclimb: opus xhigh
judgment and prose: opus xhigh
arena runners: fable high, opus high
arena cross-judge pool: opus high, fable high
swarm workers: opus high
interrogate reviewers: fable high, opus high

## codex
# budget: large (xhigh)
feature, refactoring: gpt-6.2-sol high
bug-fix: gpt-6.2-sol high
perf-issue: gpt-6.2-sol high
hillclimb: gpt-6.2-sol high
judgment and prose: gpt-6.2-sol high
arena runners: gpt-6.3-astra high, gpt-6.2-sol high
arena cross-judge pool: gpt-6.2-sol high, gpt-6.3-astra high
swarm workers: gpt-6.2-sol medium
interrogate reviewers: gpt-6.3-astra high, gpt-6.2-sol high
```

To change the name, run `python3 <this skill's folder>/scripts/rename.py <new-name>`. It renames `joji` in the installed jstack skills and agents and updates the `name:` line. Run it with `--dry-run` first and show the user the list. A plugin update brings `joji` back, so rerun it after one.

### 6. Confirm

Tell the user the config was written and that skills read it the next time they run. Re-running this skill updates it.

### 7. Offer a verification skill (optional)

Check whether the project has a way to drive the real app for proof (a `verify-*` skill, or an existing harness). If not, offer once: "want a project-local verification skill, so agents can drive the app the way a user does and prove changes work? I can generate one with /create-verification-skill." On yes, run the **create-verification-skill** skill. On no, or outside a project, move on without pushing.

### 8. Offer a formal verification skill (optional)

Check whether the project already has a formal verification skill (a project skill that runs a model checker, a proof, or another verifier against the code). If not, offer once: "want a formal verification skill, so agents can prove a key property of your code holds in every case in scope, not only the cases tests reach? I can generate one with /create-formal-verification-skill." On yes, run the **create-formal-verification-skill** skill. On no, or outside a project, move on without pushing.
