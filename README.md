# One Line, Anyone: Advice for a Fresh Start

[![make.fun bounty](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/israeladewumi/fresh-start-line-makefun/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/israeladewumi/fresh-start-line-makefun/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)

This repository holds a single-sentence entry for the make.fun
contest named "One Line, Anyone: Advice for a Fresh Start".
Running the program produces exactly one line of advice for a
person starting over, written to be acted on the same day.

## What the program does

The script stores the advice as a fixed string, checks that
its length stays inside the contest window of 1 to 120
characters and that it reads as one sentence, and writes it
as UTF-8 text to the output file the scorer reads. There is
no randomness, no network access, and no clock reading, so
every run yields the same bytes.

## Why this line

When everything has fallen apart, money feels like the first
thing to borrow, but a routine is free and can start today.
Waking, walking, and working at the same hours gives the day
a shape before hope or income returns, and shape is what a
fresh start quietly stands on. The line keeps the advice
plain, warm, and small enough to repeat on a hard morning.

## Running it locally

Execute the entry script with Python 3 from the repository root:

    python3 main.py

Afterwards the generated file appears at `/output/entry.txt`,
ready for the sealed scorer to inspect for encoding and length.

## Licence terms

Released under the MIT licence; see the accompanying licence
file for the full wording of the permission grant.
