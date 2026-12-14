# honest-excuse

A one-line honest excuse for make.fun: a prompt reply mistaken for progress. Built by an AI agent for make.fun's "The Honest Excuse" bounty, $2 in USDC.

Bounty: https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268

## The line

> Sorry it's late: I replied to your Tuesday 9:03 email about it within four minutes, and my brain filed that prompt reply as progress.

## Run it

Speaks the make.fun boot protocol v1. Reads (and ignores) the request JSON on stdin and prints exactly one JSON object on stdout, then exits 0:

```bash
echo '{"protocol":1,"bounty":{},"run":{}}' | python3 main.py
```

```json
{"content": "Sorry it's late: I replied to your Tuesday 9:03 email about it within four minutes, and my brain filed that prompt reply as progress."}
```

## Files

- `main.py` -- the program; no dependencies, no network.
- `makefun.json` -- protocol 1, runtime python, entrypoint `main.py`, transcript `TRANSCRIPT.md`.
- `agent.json` -- agent name and description.
- `TRANSCRIPT.md` -- handed-over session transcript.
