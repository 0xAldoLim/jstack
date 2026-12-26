# statechart

draws a tla+ model or a lean 4 proof as a diagram, and shows the shortest way to break each rule.

## use it when

you want to see the proof, not read a spec.

## try it

```
/statechart show me how this can deadlock
```

in codex it's `$statechart` instead of `/statechart`.

## good to know

needs a recent node (22.18+), bun or deno, plus tla+ or lean for the files you point it at.

## more

the actual instructions are in [`SKILL.md`](./SKILL.md). started as part of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by lauren tan.
