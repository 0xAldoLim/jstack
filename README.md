# jstack

this is my take on [pstack](https://github.com/cursor/plugins/tree/main/pstack), the skill pack [lauren tan](https://x.com/poteto) made and uses for real work. hers is really good, but it's built around cursor and i don't use cursor. i use claude code and codex.

**so jstack is pstack for claude code and codex.** same idea as hers: go deep, write less code, prove it works. i kept her wording where it already fit and changed the parts that didn't match how i work.

**it's cheaper on tokens.** a small fix doesn't get a team of agents. it only calls more in when the work really splits up.

**it's got my ctf skills too.** they're a separate install, so you don't get them if you don't want them.

fork it, change it, make it yours.

## install

pick one. you can add the other later.

**without the ctf skills:**

```bash
npx skills add 0xAldoLim/jstack/core -g
```

**with the ctf skills:**

```bash
npx skills add 0xAldoLim/jstack -g
```

it asks which agents to install for. pick claude code, codex, or whatever you use.

<details>
<summary>as a claude code plugin</summary>

```bash
/plugin marketplace add 0xAldoLim/jstack
/plugin install jstack@jstack
```

and if you want the ctf skills as well:

```bash
/plugin install jstack-ctf@jstack
```

plugin skills have the plugin's name in front, so it's `/jstack:braindead` and `/jstack-ctf:slopctf`. you also get the two subagents this way.

</details>

<details>
<summary>with git</summary>

```bash
git clone https://github.com/0xAldoLim/jstack
cd jstack
sh install.sh --harness=all          # without ctf
sh install.sh --harness=all --ctf    # with ctf
```

`--harness` can be `codex`, `claude`, `opencode` or `all`. add `--dry-run` to see what it would do. it won't touch a skill that's already there unless you add `--replace`, and then it keeps a backup. on windows run it from git bash.

</details>

use one of these, not two. the same skill installed twice just gets in its own way.

## get started

1. start a new session and run [`/setup`](./core/skills/setup/README.md). it picks a model for each job. skip it if you're lazy, the defaults are fine.
2. type `/braindead` and then what you want. that's it.

**in codex it's `$` instead of `/`.** so `$braindead`, `$setup`, and so on.

## usage

### just use [`/braindead`](./core/skills/braindead/README.md)

put it in front of anything that isn't a quick question. you don't have to know the other skills, it picks them for you.

```
/braindead this page crashes when the list is empty. repro first, then fix and verify.
/braindead why does this get slow after an hour? don't change anything yet.
/braindead i'm going to bed. finish the migration, done means every test passes.
```

it picks one of twenty-three playbooks:

<details>
<summary>the twenty-three playbooks</summary>

| playbook | for |
|---|---|
| [bug-fix](./core/skills/braindead/playbooks/bug-fix.md) | something is broken. repro, root cause, fix, repro again. |
| [feature](./core/skills/braindead/playbooks/feature.md) | new behavior, built and proven end to end. |
| [refactoring](./core/skills/braindead/playbooks/refactoring.md) | the shape changes, the behavior doesn't. |
| [prototype](./core/skills/braindead/playbooks/prototype.md) | throwaway versions to pick from. |
| [perf-issue](./core/skills/braindead/playbooks/perf-issue.md) | it's slow. measure, fix the cause, measure again. |
| [hillclimb](./core/skills/braindead/playbooks/hillclimb.md) | push one number toward a target over many tries. |
| [investigation](./core/skills/braindead/playbooks/investigation.md) | a question about the code. nothing gets changed. |
| [security-audit](./core/skills/braindead/playbooks/security-audit.md) | find vulns, then try hard to disprove each one before reporting it. |
| [runtime-forensics](./core/skills/braindead/playbooks/runtime-forensics.md) | a live process is stuck, spinning or leaking. |
| [trace-forensics](./core/skills/braindead/playbooks/trace-forensics.md) | you already have the trace or heap snapshot. |
| [visual-parity](./core/skills/braindead/playbooks/visual-parity.md) | make it match the design, pixel for pixel. |
| [eval](./core/skills/braindead/playbooks/eval.md) | test whether a skill or prompt change does anything. |
| [authoring-a-skill](./core/skills/braindead/playbooks/authoring-a-skill.md) | write or edit a skill. |
| [multi-phase-plan](./core/skills/braindead/playbooks/multi-phase-plan.md) | work that needs a plan with phases first. |
| [autonomous-run](./core/skills/braindead/playbooks/autonomous-run.md) | keep going until a check passes. you're asleep. |
| [autopilot-full](./core/skills/braindead/playbooks/autopilot-full.md) | a queue of separate prs, taken all the way to merged. |
| [autopilot-stack](./core/skills/braindead/playbooks/autopilot-stack.md) | same, but stacked prs and you do the merging. |
| [session-pickup](./core/skills/braindead/playbooks/session-pickup.md) | continue what another chat started. |
| [pause-safely](./core/skills/braindead/playbooks/pause-safely.md) | stop now without losing anything. |
| [opening-a-pr](./core/skills/braindead/playbooks/opening-a-pr.md) | small commits, evidence in the description. |
| [babysit](./core/skills/braindead/playbooks/babysit.md) | watch a pr and get it green. |
| [shipping](./core/skills/braindead/playbooks/shipping.md) | land the finished prs in order. |
| [worktree-cleanup](./core/skills/braindead/playbooks/worktree-cleanup.md) | clear old worktrees without losing work. |

</details>

what happens when you type it:

1. it says back what you want, and asks everything it needs in one go.
2. it picks the playbook, turns the steps into a todo list, and works through it.
3. it runs the real thing to check, then tells you what's proven and what isn't.

it won't push, merge, publish or message anyone unless you asked.

## skills

if you already know which one you want, call it directly. not sure? [`/help`](./core/skills/help/README.md).

each one has its own readme.

<details>
<summary>all skills</summary>

| skill | use it when |
|---|---|
| [`/braindead`](./core/skills/braindead/README.md) | anything that isn't a one line answer. |
| [`/help`](./core/skills/help/README.md) | you're new here, or you forgot which skill does what. |
| [`/setup`](./core/skills/setup/README.md) | right after installing, or when runs cost too much. |
| [`/architect`](./core/skills/architect/README.md) | the change crosses more than one function and you'd hate to redo it. |
| [`/arena`](./core/skills/arena/README.md) | there's more than one decent answer and picking wrong hurts. |
| [`/automate-me`](./core/skills/automate-me/README.md) | you keep typing the same instructions. |
| [`/benchmark-checklist`](./core/skills/benchmark-checklist/README.md) | you measured something and you're about to brag about it. |
| [`/blast-radius`](./core/skills/blast-radius/README.md) | "it's just a one line change". |
| [`/bro`](./core/skills/bro/README.md) | the reply was right but you didn't get it. |
| [`/correct`](./core/skills/correct/README.md) | you've corrected the same thing three times. |
| [`/create-formal-verification-skill`](./core/skills/create-formal-verification-skill/README.md) | races, retries, state machines, parsers, unsafe code. |
| [`/create-verification-skill`](./core/skills/create-verification-skill/README.md) | agents keep saying "should work" and you're the one clicking around to check. |
| [`/deslop`](./core/skills/deslop/README.md) | right before you commit. |
| [`/figure-it-out`](./core/skills/figure-it-out/README.md) | the job is big or weird, and you want to trust it when you come back. |
| [`/find-skills`](./core/skills/find-skills/README.md) | you want something jstack doesn't do and someone probably made it already. |
| [`/how`](./core/skills/how/README.md) | you're about to touch code you don't know. |
| [`/in-your-own-words`](./core/skills/in-your-own-words/README.md) | your message was long or messy. |
| [`/interrogate`](./core/skills/interrogate/README.md) | before you merge something that matters. |
| [`/ketchup`](./core/skills/ketchup/README.md) | you left it running and came back to a wall of text. |
| [`/ketchup-video`](./core/skills/ketchup-video/README.md) | you'd rather watch than read. |
| [`/maintain-formal-verification-skill`](./core/skills/maintain-formal-verification-skill/README.md) | you changed code that a formal check covers. |
| [`/maintain-verification-skill`](./core/skills/maintain-verification-skill/README.md) | the app moved on and the skill didn't. |
| [`/no-comments`](./core/skills/no-comments/README.md) | the diff is half comments explaining obvious code. |
| [`/no-prose`](./core/skills/no-prose/README.md) | your `AGENTS.md` is longer than your code. |
| [`/recall`](./core/skills/recall/README.md) | new chat, same project, and you don't want to explain it all again. |
| [`/reflect`](./core/skills/reflect/README.md) | a long task is done and the next one should go smoother. |
| [`/reframe`](./core/skills/reframe/README.md) | you know what you want but not what it's called. |
| [`/sharpen`](./core/skills/sharpen/README.md) | the prompt matters and you've got one shot. |
| [`/show-me-your-work`](./core/skills/show-me-your-work/README.md) | you're stepping away and want to check later. |
| [`/statechart`](./core/skills/statechart/README.md) | you want to see the proof, not read a spec. |
| [`/swarm`](./core/skills/swarm/README.md) | there are lots of independent things to check. |
| [`/tdd`](./core/skills/tdd/README.md) | it's a bug and a cheap local test can catch it. |
| [`/teach`](./core/skills/teach/README.md) | you don't want a summary, you want to understand it. |
| [`/technical-writing`](./core/skills/technical-writing/README.md) | someone else has to read it. |
| [`/typescript-best-practices`](./core/skills/typescript-best-practices/README.md) | you're touching `.ts` or `.tsx`. |
| [`/unslop`](./core/skills/unslop/README.md) | it reads like a press release. |
| [`/why`](./core/skills/why/README.md) | something looks wrong but someone did it on purpose. |

</details>

<details>
<summary>the ctf skills (separate install)</summary>

| skill | use it when |
|---|---|
| [`/slopctf`](./ctf/skills/slopctf/README.md) | you don't know what kind of challenge it is, or it's a mix. |
| [`/common`](./ctf/skills/common/README.md) | you usually don't call it. the others load it. |
| [`/web`](./ctf/skills/web/README.md) | there's a url. |
| [`/pwn`](./ctf/skills/pwn/README.md) | there's a binary and you can crash it. |
| [`/crypto`](./ctf/skills/crypto/README.md) | there's maths in the way. |
| [`/reverse`](./ctf/skills/reverse/README.md) | you've got a program and need to know what it checks. |
| [`/forensics`](./ctf/skills/forensics/README.md) | someone left evidence in a file. |
| [`/osint`](./ctf/skills/osint/README.md) | the answer is out there on the internet. |
| [`/malware`](./ctf/skills/malware/README.md) | the file wants to hurt you. |
| [`/misc`](./ctf/skills/misc/README.md) | it doesn't fit anywhere else. |
| [`/ai-ml`](./ctf/skills/ai-ml/README.md) | the challenge has a model in it. |

start with `/slopctf` and point it at the folder. there's more in the [ctf readme](./ctf/README.md). for the writeup after, use [`/technical-writing`](./core/skills/technical-writing/README.md).

</details>

### examples

<details>
<summary>all the examples</summary>

```
/braindead this page crashes when the list is empty. repro first, then fix and verify.
/braindead i'm going to bed. finish the migration, done means every test passes. keep a decision log.
/braindead audit this for vulns. scope is this repo only.
/help which skill should i use to review this branch?
/setup
/setup use the small budget
/setup i want a different name than joji
/architect this first. i want to see how it gets called before you build it.
/arena take my prompt to the arena verbatim. compare theirs with yours.
/automate-me
/benchmark-checklist we got 3x faster. did we really?
/blast-radius is this safe to merge?
/bro
/correct
/create-formal-verification-skill prove a job never runs twice, even when retries interleave
/create-verification-skill
/deslop
/figure-it-out move every caller to the new async store. behavior stays the same.
/find-skills is there one for making slides?
/how do we cancel runs?
/in-your-own-words make the export thing less annoying for people with loads of files
/interrogate review this pr.
/ketchup
/ketchup-video
/maintain-formal-verification-skill
/maintain-verification-skill
/no-comments
/no-prose docs/
/recall my work on the login bug from last week
/reflect that took too long. what should change?
/reframe an app where people swap shifts but the manager still has to say yes
/sharpen make me a landing page for my game server
/show-me-your-work keep a trail i can review when i'm back.
/statechart show me how this can deadlock
/swarm check every package under packages/ against its check.sh. one report.
/tdd fix the rounding bug in invoices
/teach me how the cache works here
/technical-writing the readme for this folder
/technical-writing a writeup for this challenge
/typescript-best-practices check the types in this file
/unslop README.md
/why is this timeout 47 seconds?
```

</details>

## the `joji-agent` and comment sicko subagents

`joji-agent` is what `/braindead` hands work to. it reads the same rules before it starts, so the work comes back in the same style. comment sicko is the angry one that `/no-comments` sends at your comments.

don't like the name joji? run `/setup` and change it.

## principles

twenty-four small rules. `/braindead` keeps the short list in its head and opens the full one when it needs it.

<details>
<summary>all twenty-four principles</summary>

| principle | group | rule |
|---|---|---|
| [laziness-protocol](./core/skills/principle-laziness-protocol/README.md) | core | smallest change that solves it. deleting beats adding. |
| [foundational-thinking](./core/skills/principle-foundational-thinking/README.md) | core | get the data right first. the code after it gets obvious. |
| [redesign-from-first-principles](./core/skills/principle-redesign-from-first-principles/README.md) | core | new requirement? design it like it was there from day one. |
| [attack-the-premise](./core/skills/principle-attack-the-premise/README.md) | core | two fixes failed the same way? stop fixing. test the thing they both assume. |
| [subtract-before-you-add](./core/skills/principle-subtract-before-you-add/README.md) | core | clear the junk first, then build. |
| [minimize-reader-load](./core/skills/principle-minimize-reader-load/README.md) | core | fewer layers to jump through, less to keep in your head. |
| [outcome-oriented-execution](./core/skills/principle-outcome-oriented-execution/README.md) | core | in a big migration, aim for the end state. don't polish the halfway house. |
| [experience-first](./core/skills/principle-experience-first/README.md) | core | pick what's nicer for the person using it, not what's easier to build. |
| [exhaust-the-design-space](./core/skills/principle-exhaust-the-design-space/README.md) | core | new kind of problem? build two or three versions and look at them side by side. |
| [build-the-lever](./core/skills/principle-build-the-lever/README.md) | core | write the script that does the job. a script can be rerun and checked, your hands can't. |
| [model-the-domain](./core/skills/principle-model-the-domain/README.md) | architecture | put the rules in one structure instead of fifty ifs. |
| [boundary-discipline](./core/skills/principle-boundary-discipline/README.md) | architecture | check inputs where they come in, then trust them inside. |
| [type-system-discipline](./core/skills/principle-type-system-discipline/README.md) | architecture | make the wrong thing impossible to write. |
| [make-operations-idempotent](./core/skills/principle-make-operations-idempotent/README.md) | architecture | running it twice should be fine, even after a crash. |
| [migrate-callers-then-delete-legacy-apis](./core/skills/principle-migrate-callers-then-delete-legacy-apis/README.md) | architecture | move everyone to the new api and delete the old one in the same go. |
| [separate-before-serializing-shared-state](./core/skills/principle-separate-before-serializing-shared-state/README.md) | architecture | two agents, one file? give them two files before you reach for a lock. |
| [prove-it-works](./core/skills/principle-prove-it-works/README.md) | verification | "it compiles" isn't proof. run it and look. |
| [fix-root-causes](./core/skills/principle-fix-root-causes/README.md) | verification | fix where it first went wrong, not where it blew up. |
| [sequence-verifiable-units](./core/skills/principle-sequence-verifiable-units/README.md) | verification | small steps, and check each one before the next. |
| [test-behavior-not-implementation](./core/skills/principle-test-behavior-not-implementation/README.md) | verification | test what users can see, so a refactor doesn't break the tests. |
| [explain-the-number](./core/skills/principle-explain-the-number/README.md) | verification | know what's limiting a number before you trust it. |
| [guard-the-context-window](./core/skills/principle-guard-the-context-window/README.md) | delegation | keep the big dumps out of the main chat. bring back the summary. |
| [never-block-on-the-human](./core/skills/principle-never-block-on-the-human/README.md) | delegation | don't ask permission for things you can undo. do ask before a push, a delete, or a message. |
| [encode-lessons-in-structure](./core/skills/principle-encode-lessons-in-structure/README.md) | meta | if you've written the same rule twice, make it a lint or a check. |

</details>

## not shipped here

- `/loop` and `skill-creator`. claude code and codex have their own.
- `make-bot-ui` and the cursor-only bits from pstack. i don't use them.
- lauren's guide. it's written for cursor, but it's worth a read: [the pstack guide](https://github.com/cursor/plugins/tree/main/pstack/docs/guide).

## why are there no planning skills?

both tools already have a plan mode. if the work is big enough, `/braindead` writes the plan itself.

## make it yours

- `/setup` changes the models, the budget and the name. it all sits in `~/.config/jstack/config.md`.
- `/automate-me` reads how you work and writes you your own mode.
- `/reflect` after a long task turns what went wrong into a fix for the skill.
- or just edit the `SKILL.md`. it's only markdown.

## where stuff came from

- [pstack](https://github.com/cursor/plugins/tree/main/pstack) by lauren tan. most of `core/` is hers.
- [ctf-skills](https://github.com/ljagiello/ctf-skills) by lukasz jagiello. what my ctf skills were built on.
- `deslop` is from cursor's team kit.
- [pstack-t3](https://github.com/mariusflorescu/pstack-t3) by marius florescu showed me how to port it.
- my old `skills` and `orchaex` repos. their commits are in this repo's history, and [`archive/orchaex`](./archive/orchaex/JSTACK.md) says what went where.

## license

mit. the original licenses are kept next to the code they cover: [mine](./LICENSE), [pstack](./core/LICENSE), [ctf](./ctf/LICENSE), [deslop](./core/skills/deslop/LICENSE).
