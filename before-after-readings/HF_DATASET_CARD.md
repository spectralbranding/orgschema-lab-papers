---
license: cc-by-4.0
pretty_name: Three Readings of One Weekly Figure Before and After a Change — data extract and result tables
tags:
  - time-series
  - before-after-comparison
  - regression-to-the-mean
  - control-chart
  - false-positive-rate
  - reproducibility
size_categories:
  - 10K<n<100K
configs:
  - config_name: rates
    default: true
    data_files:
      - split: train
        path: rates.csv
  - config_name: added_d1
    data_files:
      - split: train
        path: added_d1.csv
  - config_name: added_r1
    data_files:
      - split: train
        path: added_r1.csv
  - config_name: added_r2
    data_files:
      - split: train
        path: added_r2.csv
  - config_name: added_r4
    data_files:
      - split: train
        path: added_r4.csv
  - config_name: planning
    data_files:
      - split: train
        path: planning.csv
  - config_name: plan_found
    data_files:
      - split: train
        path: plan_found.csv
  - config_name: nyc_weekly
    data_files:
      - split: train
        path: nyc_weekly.csv
  - config_name: declared_b2
    data_files:
      - split: train
        path: declared_b2.csv
  - config_name: declared_b3
    data_files:
      - split: train
        path: declared_b3.csv
  - config_name: declared_b3_steps
    data_files:
      - split: train
        path: declared_b3_steps.csv
  - config_name: declared_b4
    data_files:
      - split: train
        path: declared_b4.csv
  - config_name: declared_b5
    data_files:
      - split: train
        path: declared_b5.csv
  - config_name: declared_b7
    data_files:
      - split: train
        path: declared_b7.csv
  - config_name: declared_b8
    data_files:
      - split: train
        path: declared_b8.csv
  - config_name: declared_b7_as_reported
    data_files:
      - split: train
        path: declared_b7_as_reported.csv
  - config_name: declared_b8_as_reported
    data_files:
      - split: train
        path: declared_b8_as_reported.csv
  - config_name: declared_b7_first_run
    data_files:
      - split: train
        path: declared_b7_first_run.csv
  - config_name: declared_b8_first_run
    data_files:
      - split: train
        path: declared_b8_first_run.csv
  - config_name: declared_run_lengths
    data_files:
      - split: train
        path: declared_run_lengths.csv
  - config_name: check_declared
    data_files:
      - split: train
        path: check_declared.csv
  - config_name: declared_check
    data_files:
      - split: train
        path: declared_check.csv
---

# Three Readings of One Weekly Figure Before and After a Change

The fixed data extract and the result tables of the methods note *Three Readings of One Weekly
Figure Before and After a Change: A Note on False Claims* (Zharnikov 2026, key 2026br).

The note sets three readings of a weekly figure side by side (the sign of two averages, a control
chart read as a verdict, and a two-line rule from single-case research) and reports how often each
claims a change when nothing changed. Rows declared in public on 30 December 2026, before they were
run, add other charts, regression, a reading repeated every week and a start chosen from the past
alone. The programs that produce every file here except
`nyc_weekly.csv` are at
<https://github.com/spectralbranding/orgschema-lab-papers/tree/main/before-after-readings>.

## Files

| File | What it is |
|---|---|
| `nyc_weekly.csv` | The data of record that cannot be regenerated: for every type of New York City service request and each of the 104 weeks from 2023-01-02, the number of requests created (`n`) and the number of those closed within 7 days (`k`), as downloaded on 2026-12-29. The source is updated daily and past records can be corrected, so a new download may differ. Rows keep the order in which the daily files first name each request type; the programs' results depend on that order. |
| `rates.csv` | Every reading on every series, random start and start after the worst month, with nothing changed and with a step: rates of "better", "worse" and either, with intervals, and the share of windows the two-line rule reads. |
| `added_d1.csv` | The count behind four weeks against four after the worst month. |
| `added_r1.csv` | The two-line rule after the worst month with the four weeks left out of its lines and left in. |
| `added_r2.csv` | Every reading on the windows the two-line rule agrees to read, beside all windows. |
| `added_r4.csv` | The share of simulated series that pass the rule's screen, by true correlation of neighbouring weeks. |
| `planning.csv` | The smallest step the rule reads as better in 80% of simulated series, by weeks before and after. |
| `plan_found.csv` | How often a step of the planned size is found on series it was not worked out on. |
| `paper_tables.md` | Tables 2 to 17 of the note, written from the result files. |
| `declared_b2.csv` | Declared row B2: the two-line rule read after every week from the 8th to the 26th, beside a single reading. |
| `declared_b4.csv` | Declared row B4: thirteen readings (the note's three, a run of eight, run-chart rules, cumulative-sum and exponentially weighted charts, segmented regression by three estimations) with nothing changed and with a step. |
| `declared_b3.csv`, `declared_b3_steps.csv` | Declared row B3: the readings set to one false-claim rate; the curves over step size, and the settings with the smallest steps found. |
| `declared_b5.csv` | Declared row B5: a late step, a fading change and a yearly wave. |
| `declared_b7.csv`, `declared_b8.csv` | Declared rows B7 and B8: a start chosen from the past alone, and the two-line rule after the worst month on the windows it reads. |
| `declared_b7_as_reported.csv`, `declared_b8_as_reported.csv` | The same two rows as reported on 31 December 2026, on the starts of the note's first posting. Six lines of each differ from the present files, all on the city set. Kept as a record. |
| `declared_b7_first_run.csv`, `declared_b8_first_run.csv` | The first output of the program for those rows, before a correction made under the declaration's rule 5. Kept as a record. |
| `declared_run_lengths.csv` | Run lengths with known limits, beside published figures: the tests made before row B4. |
| `check_declared.csv`, `declared_check.csv` | The second program for rows B2 and B4, and the comparison of the two programs. |
| `declared_tables.md` | Tables D1 to D29 of the results file, written from the files above. |

All files except `nyc_weekly.csv` and the four kept as records are regenerated in the repository
with fixed seeds, by `./reproduce.sh` and `./reproduce.sh --declared`. They are archived here so that
the tables of the note have a fixed, citable copy.

**Changed since the first snapshot (31 December 2026).** Three cells of the note's Table 5 were
corrected: one line of `rates.csv` and three of `added_r1.csv` (two-line rule, city set: 5.1, 8.5 and
13.3 for 4.4, 7.8 and 12.6). The start after the worst month depended on the version of Python for one
series; it no longer does. Interval columns of simulated rows in `rates.csv`, `added_r1.csv` and
`added_r2.csv` are Wilson intervals. The `declared_*` files are new. The declaration, its results
file and the programs are in the repository.

## Sources and licences

- `nyc_weekly.csv` is derived from NYC Open Data, *311 Service Requests from 2020 to Present*
  (set `erm2-nwe9`, <https://data.cityofnewyork.us/d/erm2-nwe9>), City of New York. It holds weekly
  counts by request type and no record of any person or address.
- The sales data the note also reads are not included: Tan (2014), *Sales Transactions Weekly*, UCI
  Machine Learning Repository, <https://doi.org/10.24432/C5XS4Q>, CC BY 4.0. `reproduce.sh` downloads
  that file and compares its checksum.
- The result tables are released under CC BY 4.0; the programs under MIT.

## What the tables are not

The rates on the two public sets are rates of claims, not error rates: the series can contain real
changes and seasons. Outside one declared row, which sets the readings to equal false-claim rates,
the note ranks no reading above another.

## Citation

Zharnikov, Dmitry (2026). *Three Readings of One Weekly Figure Before and After a Change: A Note on
False Claims*. Zenodo. <https://doi.org/10.5281/zenodo.25778376> (concept DOI, resolving to the latest version).

Cite this dataset by its own DOI: <https://doi.org/10.57967/hf/12875>.
