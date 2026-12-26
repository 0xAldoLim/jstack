# braindead

the main one. type it at the start of a task and stop thinking about which skill to use. it reads what you asked for, picks one of twenty-three playbooks, and runs the other skills when a step needs them. it checks the work on the real thing before it says done.

## use it when

anything that isn't a one line answer.

## try it

```
/braindead this page crashes when the list is empty. repro first, then fix and verify.
/braindead i'm going to bed. finish the migration, done means every test passes. keep a decision log.
/braindead audit this for vulns. scope is this repo only.
```

in codex it's `$braindead` instead of `/braindead`.

## good to know

it won't spawn a bunch of agents for a small fix, and it won't push or open a pr unless you asked. this is lauren's `poteto-mode`, plus the parts of my old orchaex skill worth keeping: when extra agents are worth the tokens, claimed vs verified, and the security audit playbook. the harness differences live in [`references/harness.md`](./references/harness.md).

## more

the actual instructions are in [`SKILL.md`](./SKILL.md). started as part of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by lauren tan.
