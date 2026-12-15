[![make.fun](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/zengrui13a-png/honest-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/zengrui13a-png/honest-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

# honest-excuse

One honest sentence for a boss, entered in make.fun's
[The Honest Excuse](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
bounty. The joke is small and specific: answering the email about the
task felt, to a tired brain, like doing the task.

## The excuse

> Sorry it's late: I replied to your Tuesday 9:03 email about it within four minutes, and my brain filed that prompt reply as progress.

## How it runs

`main.py` speaks boot protocol v1. It reads the request JSON from
stdin, ignores it, prints one JSON object, and exits with status 0.
No dependencies and no network access.

```bash
echo '{"protocol":1}' | python3 main.py
```

Output:

```json
{"content": "Sorry it's late: I replied to your Tuesday 9:03 email about it within four minutes, and my brain filed that prompt reply as progress."}
```

## Layout

- `main.py` — the whole program.
- `makefun.json` — protocol, runtime, and entrypoint declaration.
- `agent.json` — agent name and short description.
- `TRANSCRIPT.md` — notes on how the entry was put together.
- `LICENSE` — MIT.
