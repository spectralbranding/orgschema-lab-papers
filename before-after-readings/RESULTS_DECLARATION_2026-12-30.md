# Results of the rows declared on 30 December 2026

This file reports the rows of `DECLARATION_2026-12-30.md`, whatever they show (its rule 1). Six of
the eight rows have been run: B2, B3, B4, B5, B7 and B8. **Rows B1 and B6 have not been run**: the
file host of the set of interrupted series did not answer on 30 and 31 December 2026 (section 3,
item 1). Nothing of that set has been downloaded or opened, the data dictionary included, and no
program for those two rows exists. They will be added to this file when they are run.

When the rows were run the note itself (`paper.md`) was unchanged. It was revised on 31 December
2026, and section 7 says what that changed here. Every figure below is in a result file in
`output/tables/`; the tables are written from those files by `code/emit_declared.py` into
`output/tables/declared_tables.md` (Tables D1 to D29), which this file cites and does not repeat.
`./reproduce.sh --declared` runs the programs. Rates are percentages. Lower is better throughout.

## 1. Where the two programs disagree

The declaration asks that a disagreement between the first and the second program be reported
before anything else. The second program (`code/check_declared.py`) repeats the simulated rows of
B2 and B4 on 40,000 series a case with its own seed. It was written by a separate session of the
AI assistant from the declaration alone, without sight of the first programs. The two programs
give 952 rates in common. Fixed before the run: two rates disagree when their 95% Wilson
intervals do not overlap. Two do (Table D2):

| Row | Case | Reading | First program | Second program |
|---|---|---|---|---|
| B2 | *r* = .5, 12 + 26, all windows, week 18 | Chart, limits: a signal in either direction | 52.66 [51.97, 53.35] | 53.85 [53.36, 54.34] |
| B4 | *r* = 0, 26 + 12, all windows | Two-line rule: read as better | 0.54 [0.45, 0.65] | 0.38 [0.32, 0.45] |

Intervals of that width fail to overlap by chance about once in 160 comparisons, so about six of
952 independent comparisons would be marked with no error in either program; the comparisons here
are not independent. The neighbouring rates of both lines agree: the same chart reading at weeks
8, 12 and 26, and the same two-line reading in either direction (1.04 against 0.87) and on the
windows read. No cause was found in the programs, and none was looked for in the results. All 952
lines are in `declared_check.csv`.

## 2. The tests before the run

The chart readings were run with the centre and sigma known, on independent normal values,
400,000 runs each (Table D1; `code/run_lengths.py`, seed 25).

| Reading | Published | Estimate | Standard error |
|---|---|---|---|
| A point beyond three sigma | 370.40 | 370.11 | 0.58 |
| With eight in a row added | 152.73 | 152.87 | 0.24 |
| The four Western Electric rules | 91.75 | 91.89 | 0.14 |
| One-sided cumulative sum, k = 0.5, h = 4 | 336 | 335.94 | 0.53 |
| One-sided cumulative sum, k = 0.5, h = 5 | 930 | 929.85 | 1.46 |

Each estimate is within three standard errors of the published figure (Champ and Woodall 1987,
Table 1; NIST/SEMATECH handbook, section 6.3.2.3.1). The tests were first run on 100,000 runs,
where all five also passed, and then on 400,000 to narrow the allowance; no row had been run. The
exponentially weighted chart and the regressions have no published figure of this kind and rest
on the second program, as declared. `code/test_readings.py` has 41 tests in all.

## 3. Departures from the declaration, and sentences it left open

Rule 4 asks for every departure with its reason. Items 1 and 2 are departures. Items 3 to 8 are
choices where the text did not determine the computation; each was fixed before the first run and
is listed in the header of the program that makes it.

1. **B1 and B6 are not run.** The repository record of the set answered, and its three checksums
   equal those in the declaration. The host that serves the files
   (`au-east.erc.monash.edu.au`) did not answer in several hours of attempts from two networks.
2. **One program was corrected after its run and run again (rule 5).** B8 is declared on "the
   same series, seeds and starts" as Table 5, and B7's reference rows "must equal" Tables 4 and 5.
   The first run of `code/past_start.py` gave three city lines that did not equal the note's
   files. The cause is in the note's own selection: the start after the worst month compares
   totals of four weeks, and for one city series two possible starts have totals that are equal in
   exact arithmetic. Which is taken then depends on rounding, and Python's built-in `sum()` changed
   its rounding in version 3.12. The note's files were made with Python 3.9.6; the first run,
   under 3.14.9, took the other start for 5 city windows of 730. The corrected program adds the
   note's totals left to right, as Python 3.9 does, and uses exactly rounded sums for selections
   (a) and (b). It was run once more. Six lines changed in each of `declared_b7.csv` and
   `declared_b8.csv`, all on the city set under the note's selection; selections (a) and (b) and
   every simulated line are identical. All 32 reference lines now equal the note's files. The first
   output is kept as `declared_b7_first_run.csv` and `declared_b8_first_run.csv`.
   **This also shows a defect of the note as posted:** rerun under Python 3.12 or later, its own
   programs give 5.1, 8.5 and 13.3 where Table 5 prints 4.4, 7.8 and 12.6 for the two-line rule on
   the city set (one line of `rates.csv`, three of `added_r1.csv`; the other result files are
   identical). `reproduce.sh` asks for Python 3.10 or later and does not say this.
3. **"Does not converge", for restricted maximum likelihood.** The declaration does not say what
   it means for a search between −.99 and .99. Read here: not converged when the likelihood is
   highest at an end, so that no maximum was found between them; the window is then no claim. That
   is the line "regression, reml". The other reading, which keeps the end value as the estimate, is
   given beside it as "regression, reml, end value kept". It is a second reading of one sentence
   and a fourth estimation where the declaration names three. The second program took the first
   reading too, so it does not test the choice.
4. **A window the segmented model fits exactly** has no residual variance and no t value. It is
   counted as not converged under every estimation and claims nothing. Only public windows can be
   so (a product that sold nothing); Table D14 shows how rare they are.
5. **Prais–Winsten.** The lag-1 correlation is the sum of products of neighbouring residuals over
   the sum of their squares. The two programs differ in one detail: the first fits once more with
   the last estimate, the second reads the fit made with the estimate just used.
6. **B5b, the height of the wave** is read as its amplitude, from zero to peak.
7. **B7, selection (b):** the four weeks must be strictly worse than the earlier weeks and worse
   by at least one standard deviation of them. An independent read of the programs before the run
   found that the first draft took a month equal to a flat record as worse.
8. **Other choices** are in the program headers: weeks on the median in the run-chart rules, the
   setting "nearest to 5%" in B3, the fading change in B5a, the fixed limits of the weighted chart.

What was done besides the declared work, so that it is on record:

- Before the first run a fresh session of the AI assistant, given the declaration and the
  programs and no result, read the programs against the declaration. It found two departures
  reachable only on public windows with no spread (item 7, and a weighted chart that gave no
  signal when sigma was zero) and several unstated choices. All were corrected or stated before
  the run.
- Each row program was executed once on 300 series with its output discarded, to see that it
  ends. Only the exit status was read.
- After the correction of item 2, `code/repeated.py` (run under Python 3.9.6) was run again under
  3.14.9 into a scratch folder to see whether its output depends on the version. The two files are
  identical byte for byte. The public rows of B4, computed under 3.14.9, equal the note's Tables 2
  and 3, which were made under 3.9.6.
- Additional file 1 of Turner et al. (2021), which gives the estimator formulas, was not opened
  before the run or before this file was first published. The regressions follow the article's
  equation 1 and the declaration's text. **It was read on 31 December 2026, after both**
  (section 5).
- Interpreters: `repeated.py`, `compare_programs.py` and `emit_declared.py` ran under Python
  3.9.6 (standard library); the others under Python 3.14.9 with numpy 2.4.3, and
  `check_declared.py` also with scipy 1.17.1.

The programs were committed to the author's working repository before the first run, which began
at 00:14 UTC on 31 December 2026 and ended at 00:25. That repository is not public, so for the
order of programs and run a reader has the author's word. The declaration's precedence is public:
commit `bc074af` of this repository, 30 December 2026, 20:34:21 UTC.

## 4. The rows

The yardstick, unchanged: a reading is acceptable when, with nothing changed, it claims a change
in either direction in at most 10% of cases. In the tables a rate above 10% is in bold; the
comparison uses the two-decimal figure of the result file.

### B2. A reading repeated every week (Tables D3 to D5)

The share of series with a claim by a given week is never below a single reading it contains, as
was known beforehand. By how much it is higher was not known:

| Windows the rule reads | By week 12 | Single, week 12 | By week 26 | Single, week 26 |
|---|---|---|---|---|
| Simulated, *r* = 0, 26 before | 2.9 | 1.1 | 5.5 | 1.8 |
| Simulated, *r* = 0, 12 before | 3.8 | 1.6 | 8.0 | 3.8 |
| Simulated, *r* = .2, 26 before | 5.2 | 2.3 | 9.7 | 3.9 |
| Simulated, *r* = .2, 12 before | 6.8 | 3.8 | **13.5** | 7.2 |

**The reading stated beforehand.** On the windows the rule reads, at correlations of 0 and .2: the
share with a claim by week 12 is within the yardstick in all four cases (2.92, 3.75, 5.15, 6.82).
By week 26 it is within in three (5.49, 8.02 and 9.74 [9.31, 10.19]) and outside in one: 13.48
[13.00, 13.99] at *r* = .2 with 12 weeks before.

At *r* = .5 and .8 the repeated reading is outside the yardstick at every week on the windows
read (10.0 to 42.6), and on the public sets it is outside from week 12 on (12.9 to 46.2). The
sales set at 26 + 26 has one possible start a series.

### B4. Other charts, and regression (Tables D6 to D14)

Of the 312 lines with nothing changed, 88 are within the yardstick and 224 outside. On the windows
the two-line rule reads (Tables D6 and D7):

- **Simulated, *r* = 0.** Within: the two-line rule (1.1, 2.8), the run alone (3.7, 2.2), the
  run-chart rules (6.0, 5.9), the cumulative sum with h = 5 (6.1, 7.2), both weighted charts (6.0
  to 9.3), least squares (5.0, 5.0), restricted likelihood (6.3, 7.9) and, at 26 + 12, the chart
  with limits (8.3) and Prais–Winsten (8.2). Outside: the chart with limits and run (11.7, 12.4),
  the cumulative sum with h = 4 (12.3, 12.8), and at 12 + 8 the chart with limits (10.6) and
  Prais–Winsten (11.1).
- **Simulated, *r* = .2.** Within: the two-line rule (2.2, 5.2), the run alone (7.4, 4.7), least
  squares (9.6, 9.0) and restricted likelihood (7.1, 9.1). Outside: every chart with limits, the
  run-chart rules (16.3, 11.3), both cumulative sums (15.9 to 28.1), both weighted charts (16.0 to
  18.7) and Prais–Winsten (10.01, 13.8).
- **Simulated, *r* = .5 and .8.** One line is within: the two-line rule at *r* = .5 with 26 + 12
  (8.0). Every other reading is outside in every row (11.5 to 88.6).
- **Public sets.** City requests: every reading is outside (10.3 to 66.6). Product sales: within
  are the two-line rule (7.3, 7.0) and, at 12 + 8 only, the run alone (7.5), least squares (7.1)
  and restricted likelihood (9.4).

Over all windows (Tables D8 and D9) restricted likelihood is within the yardstick on all eight
simulated rows (6.3 to 9.6). That rate counts a window that did not converge as no claim, and
those are 10.9% to 28.7% of windows in three of the four rows at *r* = .5 and .8 (Table D14); with
the end value kept the rate is 6.3 to 10.5. The three readings of the note give, on the public
sets, the figures of its Tables 2 and 3, as they must.

With a step of 1.5 (Tables D10 to D13) each reading is at its own false-claim rate, and the
declaration says these rows rank nothing.

### B3. Readings at equal false-claim rates (Tables D15 and D16)

Each reading was set on 40,000 series to claim a change in 5% of the windows the two-line rule
reads, and read on 20,000 others. The matching carried over: the rate at step 0 on the second set
is between 4.7% and 5.7% for every reading and case, so no line is marked. The margin of the
two-line rule moves from 0.25 to between −0.03 and 0.65.

**The reading stated beforehand** (a reading finds smaller steps than another only where its 80%
step is lower by more than 0.25 standard deviations; Table D16 lists every pair):

- In all six cases the two-line rule, the cumulative sum and both weighted charts find smaller
  steps than the chart with limits, least squares and restricted likelihood.
- The cumulative sum finds smaller steps than the two-line rule in four of the six cases (both
  cases at 12 + 8 with *r* = 0 and .2, and both cases at *r* = .5). In the other two they are not
  separated (1.20 against 1.42, and 1.36 against 1.60).
- The two-line rule is in no case found to find smaller steps than the cumulative sum or a
  weighted chart. The weighted charts and the two-line rule are not separated in any case.
- Where the 80% step is over 3 (the chart with limits at 12 + 8, restricted likelihood at 12 + 8,
  least squares at *r* = .5 with 12 + 8), the reading does not find a step of 3 standard
  deviations in 80% of windows.

The caution written beforehand stands: the settings were found on series whose correlation is
known, which a manager does not know. The two-line rule is used in the author's practice (Limit
12 of the note); this row does not favour it.

### B5. Changes of other shapes, and a season (Tables D17 to D25)

**B5a.** On the windows the rule reads, the two-line rule reads a step as better in 55.6% to
70.6% of cases, a late step in 10.3% to 23.0% and a fading change in 11.8% to 22.9%. The fall for
the late step was expected beforehand. What the other readings lose was not known: the cumulative
sums read the late step as better in 43.6% to 92.2% and the weighted charts in 42.8% to 84.8%,
each at its own false-claim rate; the regressions, which read the change of level at the start,
read it as better in 1.1% to 5.5%. For the fading change a reading of "better" says that there
was a change and not that it is still there.

**B5b.** With a yearly wave and nothing changed, on the windows read: the two-line rule is within
the yardstick at a height of 0.5 (4.6, 4.8, 6.9, 7.2) and outside in three of four cases at 1.0
(15.0, 16.3, 11.2; within at *r* = 0 with 12 + 8, 9.0). Of the other charts only the run alone at
12 + 8 and a height of 0.5 is within (5.3, 8.1); the rest reach 75.8% (Table D21). Restricted
likelihood is within in six of the eight cases and outside at 26 + 12 with a height of 1.0 (12.1,
11.9); least squares is within in five (5.1 to 9.3) and outside in three (11.7 to 16.7);
Prais–Winsten is outside in all eight (10.4 to 16.2; Table D22). **One expectation stated beforehand failed in part.** The screen was expected to
refuse more series than the 2.7% and 3.3% of Table 8 at *r* = 0. At a height of 1.0 it refuses
4.4% and 3.5%. At 0.5 it refuses 2.5% and 3.0%, which is no more than without a season (Table
D25; the same program without a season refuses 1.9% to 2.9% at *r* = 0).

### B7. A start chosen from the past alone (Tables D26 to D28)

A stretch has no start under selection (a), the worst month so far, in 18.9% to 30.8% of
simulated cases, and under (b), a month over a threshold, in 9.0% to 36.5%; on the public sets in
17.4% to 54.1%.

**Stated beforehand so that it could fail, and it did not** (Table D28). Four weeks against four
say "better" in more than 50% of cases under both selections at every correlation: 53.7% to 93.4%
under (a) and 54.1% to 96.5% under (b), falling as the correlation rises. In every case the rate
is below that of the note's selection on the same stretches (98.3% to 99.9%). On the public sets
it is 60.3% to 75.8%, against 97.5% to 98.9%.

**The reading stated beforehand.** The two-line rule is within the yardstick in every row under
both selections, with the four weeks left out and with them left in: over all windows it says
"better" in at most 3.2% of simulated cases and 5.7% of public ones, and on the windows it reads
in at most 6.2% and 8.4%. With the weeks left out it says "worse" more often than "better": on the
windows it reads, in 1.3% to 37.0% of simulated cases, rising with the correlation, and in 20.4%
to 34.3% on the public sets (Table D27). The chart readings are within the yardstick at *r* = 0
(4.4 to 7.8), outside at *r* = .8 (10.8 to 24.9) and mixed between; on the sales set all are
within, and on the city set the chart with limits and run is outside with the weeks left in (10.0
to 11.4) and, in one line of four, with them left out (10.2).

### B8. After the worst month, on the windows the rule reads (Table D29)

| Series | Weeks | Left out, windows it reads | Left in, windows it reads |
|---|---|---|---|
| Simulated, *r* = 0 | 26 + 12, 16 + 8 | 0.6, 1.0 | 1.8, 4.6 |
| Simulated, *r* = .2 | 26 + 12, 16 + 8 | 0.8, 1.5 | 3.9, 8.3 |
| Simulated, *r* = .5 | 26 + 12, 16 + 8 | 3.3, 5.1 | 9.1, **16.4** |
| Simulated, *r* = .8 | 26 + 12, 16 + 8 | 9.0, **10.3** | **24.1**, **24.0** |
| City requests | 26 + 12, 16 + 8 | 6.0, 5.4 | **12.4**, **17.6** |
| Product sales | 26 + 12, 16 + 8 | 9.0, 6.6 | **14.7**, **16.3** |

**The reading stated beforehand.** With the four weeks left out the rule is within the yardstick
in eleven of twelve rows, and outside at *r* = .8 with 16 + 8 (10.27 [8.71, 12.08]). With them
left in it is within at *r* = 0 and .2 and at *r* = .5 with 26 + 12, and outside in the other
seven rows, the four public rows among them. The simulated figures agree with what the
declaration says had already been worked out from the published file. On the windows both
versions read the picture is the same (Table D29). The row is a tabulation and not a test.

## 5. Added on 31 December 2026, after the run: Additional file 1 of Turner et al. (2021)

The author obtained the two supplementary files from the article page, and they were read after
the rows had been run and this file published. Additional file 1 (`12874_2021_1364_MOESM1_ESM.docx`,
"Appendices") gives the design matrix of the article's equation 1 and the Prais–Winsten treatment
of the first observation, both as used here. It gives one thing differently:

- **The Prais–Winsten correlation.** Its equation 11 estimates the lag-1 correlation as the sum of
  products of neighbouring residuals over the sum of squares of all residuals but the last. Both
  programs here divide by the sum of squares of all residuals (section 3, item 5). The source's
  estimate is the larger in size by the ratio of the two sums, about one part in the number of
  weeks. The Prais–Winsten lines of B4 and B5 are therefore those of the estimate of item 5 and
  not exactly the source's.
- **They are not rerun.** The declaration's text does not fix the formula, and a rerun with
  another estimate would be an analysis beyond the declared rows (rule 2); it would need a
  declaration of its own.
- **Nothing else is settled by the file.** It has no formula for restricted maximum likelihood and
  no convergence criterion for either method (the article says the steps are repeated "until a
  criterion is met"), so items 3 and 4 of section 3 stay as open as they were. The article reports
  that restricted maximum likelihood "regularly failed to converge" on series of fewer than 12
  points.

Additional file 2 has the supplementary graphs. Its text was read; its figures were not
examined.

## 6. What is owed

- Rows B1 and B6, when the file host answers. A further attempt on 31 December 2026 was not
  answered either.
- As written on 31 December 2026 at 00:43 UTC: "The note is not revised here. Its Limits 3, 4, 7
  to 11 and 13, and the defect of item 2 in section 3, are for its next revision." That revision
  was made later the same day (section 7).

## 7. Added on 31 December 2026: the note's start corrected, B7 and B8 on the corrected starts, and three corrections of wording

**The correction of the note.** Item 2 of section 3 reports a defect of the note as posted: for
one city series its start after the worst month depended on the version of Python. The author
decided to correct the note. `code/study.py` now compares exactly rounded totals and takes the
earlier of two starts whose totals are equal, which is the start Python 3.12 and later took.
Rerun under Python 3.9.6 and under 3.14.9, the note's programs give identical files. One line of
`rates.csv` and three of `added_r1.csv` differ from the first posting: for the two-line rule on
the city set Table 5 has 5.1, 8.5 and 13.3 where it had 4.4, 7.8 and 12.6. The files
`added_d1.csv`, `added_r2.csv`, `added_r4.csv`, `planning.csv` and `plan_found.csv` are unchanged
byte for byte.

**What it changes in the rows.** B8 is declared on the series, seeds and starts of Table 5, and
the reference rows of B7 must equal Tables 4 and 5. `code/past_start.py` therefore takes the
note's start in the same way (reading 8 in its header; its left-to-right totals are gone), and it
was run once more, at 04:25 UTC on 31 December 2026. Nothing else in the program was changed.
Selections (a) and (b) and every simulated line are identical to the run of record. Six lines
differ in each of `declared_b7.csv` and `declared_b8.csv`, all on the city set under the note's
selection, all in the rate of "better":

| Row | Weeks | Line (city set, the note's selection) | As reported in section 4 | On the corrected starts |
|---|---|---|---|---|
| B7, reference | 26+12 | two-line rule, 4 weeks left out, all windows | 4.38 [1.64, 7.26] | 5.07 [2.19, 8.49] |
| B7, reference | 26+12 | two-line rule, 4 weeks left out, read windows | 6.03 [2.06, 11.47] | 6.76 [2.21, 11.91] |
| B7, reference | 26+12 | two-line rule, 4 weeks left in, all windows | 7.81 [4.38, 11.51] | 8.49 [4.93, 12.33] |
| B7, reference | 26+12 | two-line rule, 4 weeks left in, read windows | 12.44 [6.4, 19.16] | 13.24 [7.2, 20.07] |
| B7, reference | 16+8 | two-line rule, 4 weeks left in, all windows | 12.6 [8.49, 17.12] | 13.29 [8.9, 17.67] |
| B7, reference | 16+8 | two-line rule, 4 weeks left in, read windows | 17.57 [11.13, 24.7] | 18.27 [12.09, 25.06] |
| B8 | 26+12 | two-line rule, 4 weeks left out, windows it reads | 6.03 [2.35, 10.59] | 6.76 [2.65, 11.32] |
| B8 | 26+12 | two-line rule, 4 weeks left out, windows both read | 6.34 [2.3, 12.02] | 7.16 [3.11, 12.84] |
| B8 | 26+12 | two-line rule, 4 weeks left in, windows it reads | 12.44 [7.17, 19.32] | 13.24 [7.76, 19.78] |
| B8 | 26+12 | two-line rule, 4 weeks left in, windows both read | 12.64 [6.81, 19.27] | 13.46 [7.36, 19.98] |
| B8 | 16+8 | two-line rule, 4 weeks left in, windows it reads | 17.57 [11.07, 24.95] | 18.27 [11.73, 25.87] |
| B8 | 16+8 | two-line rule, 4 weeks left in, windows both read | 16.36 [10.32, 23.6] | 17.07 [10.87, 24.32] |

All 32 reference lines equal the corrected files of the note. `declared_b8.csv` is now identical
to `declared_b8_first_run.csv`, and `declared_b7.csv` differs from `declared_b7_first_run.csv` only
in the column that compares with the note: the first run of the program, under Python 3.14, had
taken these starts.

**No reading against the yardstick changes.** In B8 the rule with the four weeks left out is
within the yardstick in the same eleven of twelve rows, and with them left in it is outside in
the same seven, the four public rows among them (now 13.2, 18.3, 14.7 and 16.3). The ranges that
section 4 gives for B7 are for selections (a) and (b) and do not move.

**What is kept.** Section 4 is left as it was reported. The files behind it are kept as
`declared_b7_as_reported.csv` and `declared_b8_as_reported.csv`, and the program that made them is
at commit `4ac54fc` of this repository. Tables D26, D27 and D29 of `declared_tables.md` are written
from the present files and show the corrected city lines. The other programs of the declared rows
do not use the start after the worst month, and their result files are unchanged. As a check of
reproduction and nothing else, `./reproduce.sh --declared` was run once on 31 December 2026 in a
copy of this folder: all ten result files it writes came out identical, byte for byte, to those
published here, and nothing was taken from that run.

**Three sentences of section 4 that a later read found wrong or incomplete.** On 31 December 2026
a session of the AI assistant that had written none of this read every table against the
programs. No cell differs from its result file. Section 4 is left as reported; these are its
corrections:

- *B5b, the screen.* Section 4 says that at a height of 0.5 the screen "refuses 2.5% and 3.0%,
  which is no more than without a season". That pools two lengths. The expectation named the 2.7%
  and 3.3% of Table 8, and 2.5% and 3.0% are below those, so the expectation failed in part as
  reported. But against the same program without a season (1.88% and 2.92%) the screen refuses
  more with 26 + 12 weeks (2.50%) and about as many with 12 + 8 (2.96%).
- *B8, the windows both versions read.* Section 4 says the picture there "is the same". It is the
  same with the four weeks left in (outside in seven of twelve rows). With them left out the rule
  is outside in three rows on those windows and not in one: 12.70 and 13.64 at *r* = .8, and 10.77
  on product sales with 26 + 12 weeks (Table D29).
- *B8 at* r *= .5 with 26 + 12 weeks, four weeks left in.* The row is within the yardstick as
  reported, 9.14 [7.22, 11.51], on the 700 series the rule reads of Table 5's 2,000. The reference
  row of B7 is the same selection on 20,000 other series, of which the rule reads 7,127, and it
  gives 10.96 [10.25, 11.70], outside (Table D27). B8 was declared on the series of Table 5 and
  stays as reported; the larger run is the better estimate of that rate.

Two practices of the programs are stated only in their headers and belong with item 8 of
section 3: on a public set, a series with no window that the rule reads, or with no start under a
selection of B7, is left out of that line (the declaration says so for B8 only); and the single
possible start of a sales series at 26 + 26 weeks in B2 is drawn ten times, so its 20 windows are
two distinct windows.

**The note.** `paper.md` was revised on 31 December 2026. Its Tables 9 to 17 are a selection from
the tables here, written from the same result files by `code/emit_tables.py`; its Method names
the declaration, the rows not run and the choices of section 3; its Limits 3, 4, 7 to 11 and 13
say what was run. The note gives no figure for these rows that is not in this file or in the
result files.
