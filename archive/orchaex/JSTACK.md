# where orchaex went

orchaex was my orchestrator/executor skill. pstack already does most of the same job, so i folded the good parts in instead of shipping two. everything in this folder is the original, kept so nothing gets lost. nothing here gets installed.

| from orchaex | now in |
|---|---|
| when to bother with more agents, and how heavy to go | the subagents section of [`braindead`](../../core/skills/braindead/SKILL.md) |
| claimed vs verified | the same file, where it says how to report |
| no pushing without asking, no ai credit in commits | [`worker.md`](../../core/skills/braindead/worker.md) and [`opening-a-pr`](../../core/skills/braindead/playbooks/opening-a-pr.md) |
| security playbook | [`security-audit`](../../core/skills/braindead/playbooks/security-audit.md) |
| ctf campaign mode | [`workflow.md`](../../ctf/skills/common/references/workflow.md), at the end |
| eval runner and its tests | [`scripts/evals`](../../core/skills/braindead/scripts/evals/README.md) |
| credits | [`security-audit-credits.md`](../../core/skills/braindead/references/security-audit-credits.md) |

not carried over, because pstack has its own version: the ledger (`show-me-your-work`), the role prompts (`joji-agent`), the review loop (`interrogate`), the coding playbook (the feature, bug fix and refactoring playbooks), the codex profile and the workflow script. they still work from here if you want them back.
