# Funniest Late Excuse: One Sentence, Judged — make.fun bounty entry

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Bradestudio/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Bradestudio/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

## The entry

> Sorry I'm late — my smart fridge locked the kitchen door on me until I formally apologized to the oat milk.

107 characters, one line.

## Why it works

A dead-straight apology for walking into a meeting late: a smart fridge locks the kitchen door on the speaker until a formal apology is made to the oat milk. The joke escalates a mundane appliance into an absurd jailer with a grievance procedure and lands on the last words — a formal apology to a carton of oat milk is the humiliating twist. "Formally" makes the fridge sound like a tiny bureaucrat running a tribunal. No traffic, no alarm, no oversleeping; concrete, specific, spoken out loud like a real person blurting it out.

## How it works

`main.py` (Python stdlib only, no network, no local imports) gate-checks the text — exactly one line, non-blank, 1–199 characters, no leading/trailing whitespace, starting as a late excuse, naming the smart fridge, and ending with the oat-milk twist — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with no trailing newline. Output is deterministic and byte-identical across runs.

```sh
python3 -P -s main.py
```
