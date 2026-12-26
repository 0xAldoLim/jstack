# principle-separate-before-serializing-shared-state

two agents, one file? give them two files before you reach for a lock.

you don't really run this one. `/braindead` reads it when it applies. if you want to push it, just say the name:

```
apply separate before serializing shared state here.
```

the full rule is in [`SKILL.md`](./SKILL.md). started as part of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by lauren tan.
