[![make.fun · u-mgwals-release-notes-from-real-life-d5b2f040](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/Kikuk00/makefun-u-mgwals-release-notes-from-real-life-d5b2f040/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/Kikuk00/makefun-u-mgwals-release-notes-from-real-life-d5b2f040/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)

# Release Notes From Real Life

One brutally honest changelog line for an everyday minor life bug — the sock that vanished from the drawer and was never fixed.

## The line

```
v1.7.3: Patched sock drawer; one sock still missing since March, presumed dead.
```

Why the joke works: it reads exactly like a real release note — version number, flat "Patched" verb, a concrete bug — then lands the twist in the last two words: the missing sock isn't fixed, it's "presumed dead", as if the drawer filed a casualty report. The specifics make it fit this bug and no other (one sock, since March), and the line never explains itself.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, creating the directory if needed). Python 3.13, standard library only — no third-party packages. Deterministic: the same line on every run.
