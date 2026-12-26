# create-formal-verification-skill

finds the part of your code where a bug hurts most and tests reach least, proves one property of it, and leaves a skill in your project to recheck it.

## use it when

races, retries, state machines, parsers, unsafe code.

## try it

```
/create-formal-verification-skill prove a job never runs twice, even when retries interleave
```

in codex it's `$create-formal-verification-skill` instead of `/create-formal-verification-skill`.

## good to know

it tells you what was proven in plain english and what wasn't covered.

## more

the actual instructions are in [`SKILL.md`](./SKILL.md). started as part of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by lauren tan.
