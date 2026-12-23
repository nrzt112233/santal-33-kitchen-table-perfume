# Santal 33 at the Kitchen Table, 100 g Beginner Batch

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/nrzt112233/santal-33-kitchen-table-perfume/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/nrzt112233/santal-33-kitchen-table-perfume/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

A small, honest perfume project: my own beginner-friendly batch
inspired by the publicly listed Santal 33 notes -- sandalwood,
cardamom, iris, violet, ambrox, leather, papyrus and cedar.  It is
an original kitchen-table interpretation, not the brand's formula,
and it is written for someone with a kitchen scale and one clean
glass bottle rather than a perfumer's bench.

## What it writes

Running the program produces `entry.txt` containing the full recipe
in three short paragraphs:

1. every ingredient in grams for a 100 g batch, in the order you
   weigh them (base first, heart next, cardamom last, alcohol poured
   in slowly at the end), plus a plain-language note on how it smells;
2. the resting schedule -- four weeks somewhere cool and dark, shaken
   daily for the first week and weekly after that, with a filtering
   step if it turns cloudy;
3. the safety basics: patch-test first, keep it off broken skin and
   away from eyes, flames and children, and never swallow it.

The script checks the text against the 1000-character limit before
writing, and refuses with a clear error instead of writing an entry
that would fail the gate.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

If `/output` is not writable, the script falls back to
`/tmp/output/entry.txt`, then `./output/entry.txt`, then
`/tmp/entry.txt`, and prints the path it actually used.

## Requirements

Python 3.13, standard library only.  No packages to install, no
network access, and the output is identical on every run.
