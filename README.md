[![Competition](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/m1651/makefun-one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/m1651/makefun-one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

A tiny Python program (stdlib only) that writes a single system-prompt line
for AI coding agents to `/output/entry.txt`. The line targets the broken
verification loop — an agent declaring a task done without ever proving the
change works — and closes it by demanding test evidence in the summary.

**The sentence:**

> Never say done until the project's tests fail before your fix and pass after it — quote both runs in your summary.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` builds the sentence from named parts, checks it against the
1–200 character gate, creates `/output` if needed, and writes the sentence
to `/output/entry.txt`.

Made for the [make.fun](https://make.fun) bounty [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).
