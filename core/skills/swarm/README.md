# swarm

splits a job into separate slices, one worker each, one report at the end.

## use it when

there are lots of independent things to check.

## try it

```
/swarm check every package under packages/ against its check.sh. one report.
```

in codex it's `$swarm` instead of `/swarm`.

## good to know

`/arena` is one task done many times. this is many tasks done once.

## more

the actual instructions are in [`SKILL.md`](./SKILL.md). started as part of [pstack](https://github.com/cursor/plugins/tree/main/pstack) by lauren tan.
