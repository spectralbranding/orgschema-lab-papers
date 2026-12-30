# Computation scripts

Companion code for **Three Readings of One Weekly Figure Before and After a Change: A Note on False
Claims** (Zharnikov, 2026br). MIT licence. Every number the paper reports is produced here.

**Run everything from the paper root:**

```
./reproduce.sh
```

It needs `python3` (3.10 or later, standard library only) and, for the second program, `uv` or any
Python with numpy. It takes about five minutes, writes the result tables to `../output/tables/` and
each program's printed output to `../output/logs/`. All seeds are fixed in the code.

## What each script reproduces

| Script | Reproduces | Run command |
|---|---|---|
| `two_line_rule.py`, `parameters.json` | The rule itself and its ten parameters. Imported by the others; a person can redo a reading on a chart from the docstring. | none |
| `study.py` | `rates.csv`: every reading, every series, random start and start after the worst month, with nothing changed and with a step (Tables 2, 3 and 5, and the sign reading in the text). `plan_found.csv`: how often a step of the planned size is found (Table 7). | `python3 -I code/study.py DATA output/tables` |
| `added.py` | The rows declared on 2026-12-29 before the rerun. `added_d1.csv`: the count behind four weeks against four after the worst month (Table 4). `added_r1.csv`: the rule with the four weeks left in (Table 5). `added_r2.csv`: every reading on the windows the rule agrees to read (Tables 2 and 3). `added_r4.csv`: the share of series that pass the screen (Table 8). The declaration is `../DECLARATION.md`. | `python3 -I code/added.py DATA output/tables` |
| `planning.py` | `planning.csv`: the smallest step found 8 times in 10, by weeks before and after (Table 6). | `python3 -I code/planning.py output/tables` |
| `check.py` | A second program, written apart with numpy and another seed, 40,000 series per case: the main simulated rates and three sizes of the planning function. Prints; writes nothing. | `uv run --no-project --with numpy python code/check.py` |
| `emit_tables.py` | `paper_tables.md`: Tables 2 to 8 as Markdown, cell for cell from the files above. Computes nothing. | `python3 -I code/emit_tables.py output/tables` |
| `fetch.sh`, `extract.py` | The download of the two public sets, and the program that wrote the fixed weekly extract of the city set. Only needed for `./reproduce.sh --fresh`. | see `reproduce.sh` |

## Three notes that affect reproduction

- **The city file is live.** Closing dates can be corrected after the fact, so a new download may
  give slightly different figures for the city set. The extract of 2026-12-29 the paper was run on is
  archived as a dataset, and `reproduce.sh` downloads it and compares its checksum unless asked
  for `--fresh`.
- **Order matters.** Each series draws its start weeks from one seeded generator in turn, so the
  city figures depend on the order of the request types. The extract keeps the order in which the
  daily files first name them; sorting it changes the figures by a point or two.
- **`added_r2.csv` repeats some rows of `rates.csv`** (those marked `all`) with a different
  resampling seed, so the ends of an interval can differ by a few tenths. The paper takes rows
  for all windows from `rates.csv` and rows for the windows the rule reads from `added_r2.csv`.

The sales set is downloaded by `reproduce.sh` and its checksum compared; it is not redistributed
(Tan 2014, https://doi.org/10.24432/C5XS4Q, CC BY 4.0).
