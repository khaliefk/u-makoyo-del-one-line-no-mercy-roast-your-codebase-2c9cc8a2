# One Line, No Mercy: Roast Your Codebase

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/khaliefk/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/khaliefk/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

A deterministic, standard-library-only Python program that writes one
brutally honest roast of a messy codebase to `/output/entry.txt`.

The entry, in full:

> Production runs final_v7_REAL.js, the .env sits in git history, and a 2019 TODO turned load-bearing: my codebase is a crime scene with uptime.

142 characters, one sentence. Three specific messes a developer
recognizes on sight (a versioned "final" file in production, a
committed `.env` living in git history, an ancient TODO that became
structural), closed by the verdict: a crime scene that somehow stays up.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (falling back to `./entry.txt`
when `/output` is not writable) and prints the line with its character
count. The program validates the gate conditions before writing: UTF-8
text, 1 to 180 characters, a single line, not only white space. Output
is byte-identical across runs.
