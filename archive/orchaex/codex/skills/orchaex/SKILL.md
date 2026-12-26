---
name: orchaex
description: Orchestrate complex coding work with scoped execution, review, evidence and resumable checkpoints. Use for Orchaex or orchestrator-executor requests, multi-file builds, dependent migrations, defensive remediation and resuming an Orchaex run.
---

# Orchaex

Adapted from [0xAldoLim/orchaex](https://github.com/0xAldoLim/orchaex). Keep one owner for the plan, evidence and final decision.

## Select the workflow

Answer questions and small edits directly unless explicitly asked to orchestrate. Use the loop for 3+ affected files, 3+ dependent steps, parallel work or substantial defensive reviews. Respect requests for planning only.

- **Lite** for well-defined changes with a decisive test. Check the plan yourself, execute, verify each task and verify the goal.
- **Standard** by default. Add a plan checker, batch review, finding validation and bounded fixes.
- **Full** for risky or cross-cutting work. Review each task before starting its dependents.

## Model assignments

- **Orchestrator** uses GPT-6.3 Astra (`gpt-6.3-astra`) at Medium (`medium`). In ChatGPT, select this combination in the model picker. In the local Codex CLI, start with `codex --profile orchaex` if the profile is installed. The active session controls the main model.
- **Executor** uses GPT-6.2 Sol (`gpt-6.2-sol`) at High (`high`) for implementation and fixes. In local Codex, dispatch `orchaex-executor` if the named agent is available. Otherwise request both the model and reasoning effort explicitly on each executor spawn. Give the agent the context and tools needed for its scoped task.
- **Reviewer** runs separately when available. Use the runtime's default model and effort unless the user specifies them.

Use fresh agents for distinct roles when available and permitted. Only the orchestrator delegates. If the runtime cannot apply the requested model or effort, tell the user which assignment is unavailable before substituting. When delegation is unavailable and the user agrees to proceed in one session, perform separate passes and label them self-review. Report model settings only when confirmed by the runtime. Leave any required independent review pending if unavailable. When working from chat alone, review supplied artifacts, give applicable patches or precise checks and mark unobserved outcomes pending.

## Run

1. For a continuation, reconcile [the ledger](references/ledger.md) first. Inspect current inputs, repository instructions, changed files and relevant entry points. Capture the starting revision and run an appropriate baseline check before editing. Separate existing failures from regressions.
2. Record 3–7 observable end conditions and map each requirement to a task, writable paths, dependencies, acceptance criteria and a check capable of failing. If a check is missing, design it first. Check for uncovered requirements, unused work, missing interfaces and write conflicts. Allow up to three plan revisions before surfacing unresolved conflicts.
3. Freeze criteria at dispatch. Record any legitimate requirement change and its effect on evidence. Never weaken tests for a pass. Use [role briefs](references/roles.md) for execution and review. Run writers sequentially unless scopes are disjoint and dependencies satisfied. Keep unrelated edits intact.
4. Inspect the returned changes even on DONE. Resolve concerns, supply missing context or split blocked work. In standard or full, check the specification first, then quality. Confirm each material finding against actual artifacts before assigning a correction. Record rejected findings with reasons.
5. Recheck affected criteria after each fix. After three unsuccessful rounds, change strategy for at most two further rounds. Keep the configured executor model and effort unless the user authorizes a change. Stop earlier on a hard blocker. Record unresolved issues and any required decision. A parked failure still fails its criterion.
6. Personally inspect the integrated diff or deliverable and rerun checks on the final state. Start final verification from the possibility that the goal is unmet. For each end condition check existence, substance, integration and real data flow. Exercise the user path. Allow one final correction wave and rerun affected checks. Keep remaining gaps explicit.
7. Report the result, evidence, deviations, residual risks and next action. Distinguish verified, failed and untested claims. Provide a portable checkpoint for ongoing runs or device changes. Keep secrets and sensitive logs out of handoffs.

Stay within the requested scope. Pause affected work for missing authorization, irreversible choices requiring consent or unavailable essential inputs. Continue independent authorized work.
