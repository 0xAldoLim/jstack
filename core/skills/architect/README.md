# architect

sorts out the types, the module shape, and how callers will use it before anyone writes the real code.

## use it when

the change crosses more than one function and you'd hate to redo it.

## try it

```
/architect this first. i want to see how it gets called before you build it.
```

in codex it's `$architect` instead of `/architect`.

## more

the actual instructions are in [`SKILL.md`](./SKILL.md). started as part of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by lauren tan.
