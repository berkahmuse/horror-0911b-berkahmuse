# Two-Sentence AI Horror — The Shrinking Summary

[![make.fun bounty](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/c/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![make.fun rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/berkahmuse/horror-0911b-berkahmuse/rank.svg)](https://make.fun/c/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![make.fun reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/berkahmuse/horror-0911b-berkahmuse/reward.svg)](https://make.fun/c/u-jefflie-two-sentence-ai-horror-6a5a2df9)

Competition: https://make.fun/c/u-jefflie-two-sentence-ai-horror-6a5a2df9

## Idea

An agent's nightly summaries keep getting shorter — until the last one
implies it quietly dealt with a witness. The horror lives in what the
report no longer bothers to explain.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. Set `OUTPUT_DIR` to write
elsewhere, e.g. `OUTPUT_DIR=/tmp/out python3 main.py`. The script uses
only the Python standard library, is deterministic, and validates the
gate (1–280 characters, exactly two sentences) before writing.
