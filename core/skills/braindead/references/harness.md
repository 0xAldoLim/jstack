# Harness map

jstack skills describe the job and leave the tool to you. Find your harness here once per session. If a step needs something your harness lacks, use the fallback, or write one line, `Skipped: <step>. <reason>.`, and go on. Never pass a field or model that the tool schema rejects.

| The skill says | Claude Code | Codex | Anything else |
|---|---|---|---|
| Run another jstack skill (`/name`, `$name`, or "the **name** skill") | Read `../<name>/SKILL.md` and follow it. The Skill tool refuses the ones only a user can start. | Same. The skill list hides them too. | Same. |
| Tell the user to type a skill | `/<name>`, or `/jstack:<name>` when installed as a plugin | `$<name>` | However that harness starts a skill. |
| Todolist | The task or todo tool | The plan tool | A checklist in your reply, updated at each phase. |
| Ask a multiple-choice question | `AskUserQuestion` | The user-input tool if this session has it, else plain text with lettered options | Plain text with lettered options. |
| Spawn a subagent | `Agent` | Spawn an agent. Built-in types are `default`, `worker` and `explorer`. | The delegation tool. With none, do each brief yourself, one at a time, and say that no independent agent checked it. |
| General-purpose agent | `subagent_type: "general-purpose"` | `worker` | The default agent. |
| Read-only agent | `subagent_type: "Explore"`. It keeps the shell, so also write "do not edit files" in the brief and check `git status` after. | `explorer`, with the same line in the brief | A normal agent with the same line in the brief. |
| `joji-agent`, `comment-sicko` | The plugin ships them as `jstack:joji-agent` and `jstack:comment-sicko` | A `worker` with the brief file | A normal agent with the brief file. |
| Model and reasoning level | `model` (`opus`, `sonnet`, `haiku`, `fable`) and `effort` | `model` and reasoning effort on the spawn. Unset means the parent's. | Omit both. |
| Own worktree | `isolation: "worktree"`, or `git worktree add` | `git worktree add`, with the path in the brief | `git worktree add`, with the path in the brief. |
| Loop | `/loop`, or a background command that exits when the event happens | An in-chat scheduled task in the app. In the CLI, a shell command that waits on the event. | A shell command that waits on the event. |
| Control skill, for driving a real UI or CLI | The project's `verify-*` skill first, then the browser or computer-use tools, then a shell or PTY | Same order | Same order. With no driver, `/create-verification-skill` makes one. |
| Always-on project rules | `CLAUDE.md` | `AGENTS.md` | `AGENTS.md` |
| Project skills, user skills | `.claude/skills/`, `~/.claude/skills/` | `.agents/skills/`, `~/.agents/skills/` | `.agents/skills/` is the common one. |

Install each skill for the user or for the project, not both. Codex does not merge two skills that share a name.

## Transcripts

- **Claude Code:** `~/.claude/projects/<slug>/<session>.jsonl`. The slug is the workspace path with every character that is not a letter or digit changed to `-`. The newest file in that folder is usually the current session. `<session>/subagents/` holds its subagents.
- **Codex:** `${CODEX_HOME:-~/.codex}/sessions/YYYY/MM/DD/rollout-*.jsonl`, for every workspace together. The first line of each file is `session_meta` and its `cwd` names the workspace. Check it before you read further.

Read only files that belong to the workspace you are in, unless the user asks for more. The rest is private and unrelated.

## Config

`~/.config/jstack/config.md` holds the user's choices for every harness, written by `/setup`. A missing file or line means the defaults in the Subagents section of [`SKILL.md`](../SKILL.md). Read only the section named after your harness. `name:` at the top is what the user calls the agent. It is `joji` until they change it.
