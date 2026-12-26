# Orchaex for Codex and ChatGPT

This edition runs the Lite, Standard and Full coding workflows, including scoped implementation, review, evidence and resumable progress. It supports defensive remediation.

| Role | Model | Reasoning |
|---|---|---|
| Orchestrator | GPT-6.3 Astra | Medium |
| Executor | GPT-6.2 Sol | High |
| Reviewer | Runtime default | Runtime default |

## Install in Codex

Use a current Codex client with access to both models. Clone the repository and run the commands from the repository root. The skill installs in your personal skills directory. The named profile applies when you launch Orchaex with it.

```sh
git clone https://github.com/0xAldoLim/orchaex.git
cd orchaex
```

**macOS and Linux**

```sh
orchaex_codex_home="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$HOME/.agents/skills" "$orchaex_codex_home/agents"
cp -R codex/skills/orchaex "$HOME/.agents/skills/"
cp codex/agents/orchaex-executor.toml "$orchaex_codex_home/agents/"
cp codex/orchaex.config.toml "$orchaex_codex_home/"
```

**Windows PowerShell**

```powershell
$orchaexCodexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$orchaexSkills = Join-Path $HOME '.agents/skills'
$orchaexAgents = Join-Path $orchaexCodexHome 'agents'
New-Item -ItemType Directory -Force -Path $orchaexSkills, $orchaexAgents | Out-Null
Copy-Item -LiteralPath 'codex/skills/orchaex' -Destination $orchaexSkills -Recurse -Force
Copy-Item -LiteralPath 'codex/agents/orchaex-executor.toml' -Destination $orchaexAgents -Force
Copy-Item -LiteralPath 'codex/orchaex.config.toml' -Destination $orchaexCodexHome -Force
```

If upgrading an older installation under `~/.codex/skills/orchaex`, update that copy in place or move it to the new skills directory to avoid registering two copies.

### Run

Open the project you want to work on. In the CLI, run `codex --profile orchaex`. In the desktop app or IDE, start a new session and select **GPT-6.3 Astra** with **Medium** reasoning. Invoke the skill with a task.

> $orchaex Use Standard. Plan this migration, delegate each implementation task to orchaex-executor, then review the changes and verify the final result.

The named executor uses its TOML model and reasoning settings on each dispatch. Model access, configured defaults and available subagent tools depend on the client and workspace. [Codex profiles](https://learn.chatgpt.com/docs/config-file/config-advanced#profiles) · [Subagent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agents)

## Import into ChatGPT

Zip the `codex/skills/orchaex` folder so that `orchaex/SKILL.md` and its references are in the archive. Use one of these commands from the repository root.

```sh
(cd codex/skills && zip -r ../../orchaex.zip orchaex)
```

```powershell
Compress-Archive -LiteralPath 'codex/skills/orchaex' -DestinationPath 'orchaex.zip' -Force
```

Open **Plugins → Skills → Add → Upload from your computer**, select the ZIP and check that Orchaex appears under **Installed**. In the chat picker select **GPT-6.3 Astra → Medium** and ask Orchaex to delegate to an executor. The skill requests GPT-6.2 Sol at High from ChatGPT's subagent runtime. ChatGPT controls which models and reasoning levels are available, and the skill reports when it cannot confirm the assignment. [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [ChatGPT model picker](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt)

When moving a run between devices, bring its `progress.md` ledger and the relevant project revision or patch.
