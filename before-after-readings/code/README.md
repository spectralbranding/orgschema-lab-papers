# Computation scripts

Companion code for **Three Readings of One Weekly Figure Before and After a Change: A Note on False
Claims** (Zharnikov, 2026br). MIT licence. Every number the paper reports is produced here.

**Run everything from the paper root:**

```
./reproduce.sh
```

It needs `python3` (3.9 or later, standard library only) and, for the second program, `uv` or any
Python with numpy. It takes about five minutes, writes the result tables to `../output/tables/` and
each program's printed output to `../output/logs/`. All seeds are fixed in the code. Another
interpreter is chosen with `PYTHON="uv run --no-project python" ./reproduce.sh`; the result files of
the paper's Tables 2 to 8 are the same, byte for byte, under Python 3.9.6 and 3.14.9.

## What each script reproduces

| Script | Reproduces | Run command |
|---|---|---|
| `two_line_rule.py`, `parameters.json` | The rule itself and its ten parameters. Imported by the others; a person can redo a reading on a chart from the docstring. | none |
| `study.py` | `rates.csv`: every reading, every series, random start and start after the worst month, with nothing changed and with a step (Tables 2, 3 and 5, and the sign reading in the text). `plan_found.csv`: how often a step of the planned size is found (Table 7). | `python3 -I code/study.py DATA output/tables` |
| `added.py` | The rows declared on 2026-12-29 before the rerun. `added_d1.csv`: the count behind four weeks against four after the worst month (Table 4). `added_r1.csv`: the rule with the four weeks left in (Table 5). `added_r2.csv`: every reading on the windows the rule agrees to read (Tables 2 and 3). `added_r4.csv`: the share of series that pass the screen (Table 8). The declaration is `../DECLARATION.md`. | `python3 -I code/added.py DATA output/tables` |
| `planning.py` | `planning.csv`: the smallest step found 8 times in 10, by weeks before and after (Table 6). | `python3 -I code/planning.py output/tables` |
| `check.py` | A second program, written apart with numpy and another seed, 40,000 series per case: the main simulated rates and three sizes of the planning function. Prints; writes nothing. | `uv run --no-project --with numpy python code/check.py` |
| `emit_tables.py` | `paper_tables.md`: Tables 2 to 17 of the paper as Markdown. Tables 2 to 8 are cell for cell from the files above. Tables 9 to 17 are the paper's selection from the rows of the second declaration, from the `declared_*.csv` files, rounded to one decimal (Table 12 to two). | `python3 -I code/emit_tables.py output/tables` |
| `repeated.py` | Row B2 of the second declaration (`../DECLARATION_2026-12-30.md`): the two-line rule read after each week from the 8th to the 26th. `declared_b2.csv`. Standard library. | `python3 -I code/repeated.py DATA output/tables` |
| `readings.py` | The readings of rows B3 to B7 on many series at once: the two-line rule and the note's chart, the run of eight, run-chart rules, cumulative sum, exponentially weighted average, segmented regression by three estimations. Imported by the next three; its header lists every choice the declaration left open. | none |
| `other_readings.py` | Rows B4, B3 and B5: `declared_b4.csv`, `declared_b3.csv`, `declared_b3_steps.csv`, `declared_b5.csv`. | `uv run --no-project --with numpy python code/other_readings.py DATA output/tables` |
| `past_start.py` | Rows B7 and B8: `declared_b7.csv`, `declared_b8.csv`. Two earlier outputs are kept as records and are written by no program now: `declared_b7_first_run.csv` and `declared_b8_first_run.csv`, before a correction made under rule 5 of the declaration; and `declared_b7_as_reported.csv` and `declared_b8_as_reported.csv`, the rows as reported on 31 December 2026, on the starts of the paper's first posting. The header says what changed each time, and so do sections 3 and 7 of the results file. | `uv run --no-project --with numpy python code/past_start.py DATA output/tables` |
| `run_lengths.py`, `test_readings.py` | The tests the declaration asks for before row B4: run lengths with known limits against Champ and Woodall (1987) and the NIST handbook, `declared_run_lengths.csv`; and 41 tests of the readings (`uv run --no-project --with numpy --with scipy --with pytest pytest code/test_readings.py`). | `uv run --no-project --with numpy python code/run_lengths.py output/tables` |
| `check_declared.py` | The second program for the simulated rows of B2 and B4, written apart from the declaration alone: `check_declared.csv`. | `uv run --no-project --with numpy --with scipy python code/check_declared.py output/tables` |
| `compare_programs.py` | Sets the two programs side by side, `declared_check.csv`, and prints the rates on which they disagree. Computes nothing else. | `python3 -I code/compare_programs.py output/tables` |
| `emit_declared.py` | `declared_tables.md`: Tables D1 to D29 from the files above, cell for cell. The results are reported in `../RESULTS_DECLARATION_2026-12-30.md`. | `python3 -I code/emit_declared.py output/tables` |
| `fetch.sh`, `extract.py` | The download of the two public sets, and the program that wrote the fixed weekly extract of the city set. Only needed for `./reproduce.sh --fresh`. | see `reproduce.sh` |

The rows of the second declaration are run by `./reproduce.sh --declared` (about fifteen minutes; it
needs `uv`, which fetches numpy and scipy). Rows B1 and B6 of that declaration have no program: the
host of their data set did not answer on 30 and 31 December 2026, and nothing of the set was
downloaded.

## Four notes that affect reproduction

- **The city file is live.** Closing dates can be corrected after the fact, so a new download may
  give slightly different figures for the city set. The extract of 2026-12-29 the paper was run on is
  archived as a dataset, and `reproduce.sh` downloads it and compares its checksum unless asked
  for `--fresh`.
- **Order matters.** Each series draws its start weeks from one seeded generator in turn, so the
  city figures depend on the order of the request types. The extract keeps the order in which the
  daily files first name them; sorting it changes the figures by a point or two.
- **The start no longer depends on the Python version; it did in the first posting.** The start after the worst
  month compares totals of four weeks, and for one city series two possible starts have equal totals
  in exact arithmetic. Python's built-in `sum()` rounds differently from version 3.12 on, so the
  start taken for 5 city windows of 730 depended on the interpreter: the first files, made with
  Python 3.9.6, gave 4.4, 7.8 and 12.6 for the two-line rule on the city set in Table 5. Since
  31 December 2026 `study.py` compares exactly rounded totals (`math.fsum`) and takes the earlier
  start, on any version, and Table 5 has 5.1, 8.5 and 13.3 (one line of `rates.csv`, three of
  `added_r1.csv`; the other result files of Tables 2 to 8 did not change). `past_start.py` takes the
  start in the same way. The files are identical under Python 3.9.6 and 3.14.9, which was checked and
  is not guaranteed by the code: other sums in the rule round differently between versions in their
  last digit, and a comparison tied to that precision could still differ.
- **`added_r2.csv` repeats some rows of `rates.csv`** (those marked `all`) with a different
  resampling seed, so the ends of an interval can differ by a few tenths. The paper takes rows
  for all windows from `rates.csv` and rows for the windows the rule reads from `added_r2.csv`.

The sales set is downloaded by `reproduce.sh` and its checksum compared; it is not redistributed
(Tan 2014, https://doi.org/10.24432/C5XS4Q, CC BY 4.0).
