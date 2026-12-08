[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/akunclipsai-dot/coding-agents-sentence/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/akunclipsai-dot/coding-agents-sentence/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

A make.fun bounty entry: one system-prompt line for AI coding agents that
targets the broken verification loop — hallucinated library calls, test
claims never actually run, and unconfirmed work reported as done.

## The line

> Verify every library call against the installed version's docs, run the tests, and list what you could not confirm before claiming done.

## How it works

`main.py` (Python 3.13, standard library only, deterministic — no clock, no
random, no network) writes that one line to `entry.txt` in the output
directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`). It validates the gate
itself before writing: 1–200 UTF-8 characters, not only whitespace, exactly
one line.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# wrote out/entry.txt: 136 characters
```

## Why this line

- It closes **all three loops the judge's own brief names**: check a call
  against the real library, run the test before declaring done, and state
  what could not be confirmed. Most one-loop lines only do one of these.
- It names concrete, checkable behaviour — "the installed version's docs"
  (the version that is actually installed is the source of truth; an API can
  exist in another version), "run the tests", "list what you could not
  confirm" — so it can be pasted into a system prompt or `CLAUDE.md`
  unchanged, with no editing left for the reader.
- It is grounded in real, documented failure modes: ~42% of LLM code
  snippets reference APIs that do not exist; agents report "all tests
  passing" for tests they never ran; and Anthropic's own guidance is that
  an agent "stops when the work *looks* done" unless it has a check it can
  run — so the fix is to demand evidence, not a claim.
- It reads as one fix, not advice: three verbs in one time-ordered flow
  ("verify → run → list … before claiming done").

## Bounty

- Bounty: [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
- Prize: $2 total (10 paid places) · Entry fee: none
- Deadline: 9 December 2026, 05:15 WIB
