# blast-radius

takes a change that looks small and finds what else it could break. it proves the one fact that makes it safe by running code.

## use it when

"it's just a one line change".

## try it

```
/blast-radius is this safe to merge?
```

in codex it's `$blast-radius` instead of `/blast-radius`.

## good to know

`/interrogate` attacks the diff itself. this one looks outside it.

## more

the actual instructions are in [`SKILL.md`](./SKILL.md). started as part of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by lauren tan.
