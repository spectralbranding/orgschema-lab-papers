# Rows declared before they are run: second declaration, 30 December 2026

This file is committed to this public repository before the programs that compute its rows are
written and before the public set of interrupted series is downloaded. The date of the commit is in
the history of the repository. The first declaration (`DECLARATION.md`) was written in a working
repository that is not public, so a reader had the author's word for the order of events (Limit 5
of the note). For the rows below a reader has the commit.

The rows answer limits the note names: a public set of interrupted series that was not used
(Limit 7), two parameters of the rule that were tuned and not tested on other data (Limit 4), a
reading repeated every week (Limit 8), other charts and regression (Limit 10),
readings compared at equal false-claim rates (Limit 11), changes of other shapes and series with a
season (Limit 9), and a start chosen from the past alone (Limit 13). One more row tabulates the
comparison of Table 5 on the windows the rule reads.

## What has been seen when this is written

- The note as first posted (v1.0.0), its programs and its result files, in full.
- The printed output of the second program (`output/logs/check.log`), which gives the rate of a
  single reading at 26 + 18 weeks on simulated series: 2.2% at a correlation of 0 and 4.0% at .2.
  This is one of the comparison figures of row B2.
- A check made on 30 December 2026 and not kept as a result: the first program's rule on four other
  seeds of 20,000 simulated series each, for the four rows of Table 2 at correlations of 0 and .2.
  The two-line rule claimed a change in 0.9% to 1.1%, 2.7% to 2.9%, 1.9% to 2.2% and 4.5% to 4.7%
  of series; the chart with limits in 8.8% to 8.9%, 11.2% to 11.7%, 15.4% to 15.9% and 17.0% to
  17.4%.
- Of the set of interrupted series: its repository record (four file names, their sizes and
  checksums, the licence) and the published data note that describes the files. No file of the set
  has been downloaded or opened, the data dictionary included.
- For row B8: the published file `added_r1.csv` in full. A simulated series gives one window, so
  the simulated rows of B8 are the quotient of two of its columns, and they have been worked out.
  With the four weeks left in, the two-line rule says better in about 2% to 8% of the windows it
  reads at correlations of 0 and .2, in 9% and 17% at .5 and in 24% at .8; with them left out, in
  about 1% to 2%, in 3% and 5%, and in 9% and 10%. For the public sets the same division gives
  roughly 12% to 17% left in and 6% to 9% left out; the declared rows average within a series and
  have not been computed.
- For row B3: the first version of the second program printed a comparison the note no longer
  uses, a chart whose limits were widened until it claimed as seldom as the two-line rule. Its
  figures were seen on 28 and 29 December 2026. B3 contains a comparison of that kind at another
  rate.
- For row B4, the sources of its settings, read on 30 December 2026: sections 6.3.2.3, 6.3.2.3.1
  and 6.3.2.4 of the NIST/SEMATECH handbook; the text of Anhøj and Olesen (2014) and of Anhøj
  (2015), without their tables, which are images; the Methods and the Discussion of Turner et al.
  (2021). They give results for their own designs:
  false signals near 5% for the two run-chart rules on independent values, and confidence
  intervals that are too narrow for most regression methods on short autocorrelated series.
- Nothing of rows B1, B2, B3, B4, B5, B6 or B7. No program for any row of this file has been
  written.

## The yardstick

Unchanged from the note: a reading is acceptable when, with nothing changed, it claims a change in
either direction in at most 10% of cases from a random start. The 10% is a working limit with no
external grounding.

## Row B1. The readings on a public set of interrupted series

**The set.** Turner, Korevaar, Forbes, Karahalios and McKenzie (2023), *Interrupted Time Series
Datasets from Studies Investigating the Impact of Interventions or Exposures in Public Health and
Social Science*, Monash University, DOI 10.26180/24287338, version 3, CC BY 4.0: 430 series.
Checksums (md5) from the repository record: `time_series_data.xls` 8bdf37a409fbbd0c4505133667970c45;
`study_information.xls` f62e56d31361090a6f5efe8d76cdfeb2; `data_dictionary.xls`
557da1227409026e7d88d17c7c241df0.

**Order of work.** (1) The files are downloaded and their checksums compared. (2) The data
dictionary alone is opened, and the names of its variables are mapped onto the terms used below, in
the header of the program. A term with no counterpart makes the rule that uses it "not applicable";
it is not replaced by another rule. (3) The program is run.

### B1a. Where no interruption is recorded

- **Segment.** Only the first segment of each series is read, the points before its first recorded
  interruption.
- **Points.** In the order of the time variable. Points marked as outliers or as part of a
  transition period are not used, and no window spans one: the longest unbroken run of the first
  segment is taken, the earliest if two are equal.
- **Lengths.** A series enters the rows for 12 + 8 points if that run has at least 20 points, and
  the rows for 26 + 12 if it has at least 38. The number of series at each length is reported,
  whatever it is.
- **Time interval.** Weekly, monthly and other intervals are read alike, a point standing for a
  week of the rule. The number of series by interval is reported. Rates are not split by interval.
- **Volume.** A series whose outcome is a count with fewer than one event a point on average over
  the run is left out, which is step 7 of the rule applied to the series; the number left out is
  reported.
- **Starts.** Ten random starts a series, drawn with replacement, each read both ways round, 20
  windows, as for the public sets of the note. Seed of the draws: 11.
- **Readings.** Those of Table 2 of the note: the two-line rule over all windows, the share of
  windows it reads, the two-line rule on the windows it reads, the chart with limits, the chart
  with limits and run; and the sign of two averages over all points.
- **With nothing added and with a step.** As in Tables 2 and 3: with nothing added, and with a step
  of 1.5 times the spread about a straight line through the window added to the points after.
- **Intervals.** Each series contributes the average over its windows. Whole studies are resampled
  500 times, because the series of one study are not independent (seed 12). If the files carry no
  study identifier, whole series are resampled and this is said.
- **What the rows are.** Rates of claims where no interruption is recorded. They are not error
  rates: a first segment can hold a trend, a season and changes nobody recorded.
- **Reading, stated beforehand.** For each reading and length: within the yardstick if it claims a
  change in at most 10% of windows, outside it otherwise. Nothing more is read into the row.

### B1b. At the recorded interruption

- **Windows.** For each series with a recorded direction of benefit: the last points of the first
  segment and the first points of the second. Marked points at the boundary are dropped; the run
  before must be unbroken and end at the last unmarked point of the first segment, and the run
  after must be unbroken and begin at the first unmarked point of the second.
- **The rule as it prescribes.** It is not known whether an interruption followed a bad spell, so
  by step 6 of the rule the last four points before the start are left out of its lines. The
  lengths are therefore 16 + 8 and 26 + 12. The chart takes its limits from the same points.
- **Reported.** For each reading the shares of series read as better (in the recorded direction of
  benefit), as worse, and with no claim; for the two-line rule also the share it does not read; and
  the three-by-three table of the two-line rule against the chart with limits and run.
- **What the row is.** A description of what each reading says at an intervention that a published
  study examined. It is not power: the true effects are not known, and published series are
  selected. Stated beforehand: no reading is called better or worse than another on this row.

## Row B6. The two tuned parameters on a set not used to tune them

Both parts use the windows of B1a with nothing added.

- **B6a, the screen at .3.** The two-line rule is run a second time with the screen switched off
  and everything else unchanged. Reported: its rate of claims on the windows the screen passes and
  on the windows the screen refuses, at both lengths, with intervals as in B1a. The screen is there
  so that the windows it passes stay within the yardstick and the windows it refuses would not.
  Stated so that it can fail: (i) the rate on passed windows is at most 10%; (ii) the rate on
  refused windows is higher than on passed windows, with intervals that do not overlap. If (i)
  fails, the screen at .3 does not do on this set what it was set to do. If (ii) fails, the screen
  is not what separates the windows. If fewer than 30 series have a refused window at a length,
  (ii) is reported as not testable at that length. The caution of B1a applies: the set is not a
  certified null.
- **B6b, the minimum of one item a point.** For count outcomes: the number of series the minimum
  removes, and the rule's rate of claims on those series, read as if the minimum did not apply,
  beside its rate on the count series it keeps. If the minimum removes fewer than 10 series, the
  part is reported as not testable on this set.

## Row B2. A reading repeated every week

- **Series.** Simulated series as in the note (first-order autoregressive, normal, correlations of
  0, .2, .5 and .8), 20,000 a case (seed 13); the city set and the sales set of the note, from the
  same files. The set of interrupted series is not used for this row.
- **The repeated reading.** With 26 and with 12 weeks before, the two-line rule is read after each
  week from the 8th to the 26th week after, each time on all the weeks after so far and with the
  count needed for that number of weeks. A claim in either direction stops the series.
- **Reported.** For the two-line rule, over all windows and over the windows it reads: the share of
  series with a claim by week 8, 12, 18 and 26, beside the rate of a single reading made at week 8,
  12, 18 and 26 on the same series. The share read as better alone is in the result file.
- **The chart.** A week beyond a limit, or a run of eight, anywhere in the weeks so far is already
  a cumulative reading, so repeating it changes nothing. Both chart readings are given once at each
  of the four horizons, for reference.
- **Public sets.** City: ten random starts a series, both ways round, windows of the weeks before
  plus 26 (seed 14). Sales: the series have 52 weeks, so 26 + 26 leaves one start a series and
  12 + 26 leaves 15 possible starts, drawn ten times with replacement. Intervals resample whole
  series 500 times (seed 15); for simulated series they are Wilson intervals.
- **Second program.** The vectorised second program repeats the simulated rows on 40,000 series
  with its own seed. A disagreement beyond the intervals is reported before anything else.
- **Known beforehand, and not known.** The share with a claim by a given week cannot be lower than
  any single reading it contains. By how much it is higher is not known.
- **Reading, stated beforehand.** On the windows the rule reads, at correlations of 0 and .2: the
  share with a claim by week 12, and by week 26, is within the yardstick of 10% or it is not.

## Rows B4, B3, B5, B7 and B8: what they share

These five rows use simulated series and the two public sets of the note. They use no file of the
set of interrupted series. Simulated series are as in the note: first-order autoregressive, normal,
unit variance. Lower is better throughout. Intervals are Wilson intervals for simulated series; for
a public set each series contributes the average over its windows and whole series are resampled
500 times.

## Row B4. Other charts, and regression

Limit 10 of the note names readings that were not run. Five of them are run here, with settings
taken from a named source and fixed in this file.

**Centre and sigma.** Unless said otherwise the centre is the average of the weeks before, and
sigma is their mean moving range divided by 1.128, the estimate behind the limits of the note's
chart (2.66 = 3 / 1.128). Each reading is made on the weeks after. A signal on the better side
reads "better" and on the worse side "worse"; both can happen in one window, as for the note's
chart.

- **Run alone.** Eight weeks after in a row on one side of the centre, with no limits: the run of
  the note's "chart, limits and run", by itself.
- **Run-chart rules.** The two rules of Anhøj and Olesen (2014, doi:10.1371/journal.pone.0113825),
  used before and after a change as in Anhøj (2015, doi:10.1371/journal.pone.0121349). The line is
  the median of the weeks before. Weeks on the median are not counted, and n is the number of weeks
  of the whole window that are not on it. A signal is given when the longest run on one side of
  the median is longer than log2(n) + 3 rounded to the nearest whole number, or when the line is
  crossed fewer times than the lower 5th percentile of a binomial distribution with n − 1 trials
  and probability one half. Runs and crossings are counted over the whole window, as in the
  source. A signal has no direction in the source. Here it reads "better" when more of the weeks
  after lie on the better side of the median than on the worse side, "worse" in the opposite case,
  and it is no claim when the two numbers are equal.
- **Cumulative-sum chart.** The tabular form of the NIST/SEMATECH handbook (section 6.3.2.3): two
  sums that start at zero at the first week after; each adds the week's distance from the centre
  on its side, less k, and is never below zero; a signal when a sum exceeds h. The handbook's rule
  of thumb, which it takes from Montgomery, is k at half the shift to be found and h "around 4 or
  5". Here k = 0.5 sigma, for a shift of one sigma, and both values of h are run: 4 sigma and 5
  sigma.
- **Exponentially weighted chart.** Section 6.3.2.4 of the handbook: the weighted average starts
  at the centre and gives the newest week the weight lambda; a signal when it lies beyond the
  centre plus or minus L times sigma times the square root of lambda / (2 − lambda). The handbook
  gives lambda as usually between 0.2 and 0.3, and L = 3. Both ends are run: lambda = 0.2 and
  lambda = 0.3, each with L = 3.
- **Segmented regression.** The model of Turner, Forbes, Karahalios, Taljaard and McKenzie (2021,
  doi:10.1186/s12874-021-01364-0), fitted to the whole window: a level and a slope before the
  start, a change of level at the start and a change of slope after it, with errors that follow a
  first-order autoregression. A change is claimed when the two-sided test of the change of level
  is significant at .05, by the t distribution on n − 4 degrees of freedom, n being the weeks of
  the window; it reads "better" when the estimated change of level is to the better. The change of
  slope is fitted and not read. Three estimations: ordinary least squares, which ignores
  autocorrelation; Prais–Winsten, with the lag-1 correlation estimated from the residuals and the
  fit repeated until that estimate moves by less than .001, or 100 times; and restricted maximum
  likelihood, with the correlation sought between −.99 and .99 and no small-sample correction of
  the degrees of freedom. Turner et al. recommend ordinary least squares for series of about 12
  points or fewer and restricted maximum likelihood for longer ones; all three are reported at
  both lengths. A window on which an estimation does not converge counts as no claim, and the
  share of such windows is reported.

**Series.** Simulated, correlations 0, .2, .5 and .8, weeks 26 + 12 and 12 + 8, 20,000 a case
(seed 16). The three readings of the note's Table 2 are run on the same series, so that all
columns come from one set of series; Tables 2 and 3 of the note stay as they are. The city set and
the sales set, on the windows of Table 2, with the same starts.

**Reported.** With nothing changed: the rate of claims in either direction; "better" alone is in
the result file. With a step of 1.5 to the better (standard deviations, on simulated series at
correlations of 0 and .2; 1.5 times the spread about a straight line through the window on the
public sets, as in Table 3): the share read as better. Each on all windows and on the windows the
two-line rule reads. The resampling of the public sets has seed 23.

**Tests before the run.** The chart readings are first run with the centre and sigma known, on
independent normal values, against published in-control average run lengths: 370.40 for a point
beyond three sigma, 152.73 with eight in a row added and 91.75 with the four Western Electric rules
(Champ and Woodall 1987); 336 and 930 for a one-sided cumulative-sum chart with k = 0.5 and h = 4
and 5 (the handbook's table, section 6.3.2.3.1). No figure of that kind was read for the
exponentially weighted chart or for the regressions; they rest on the second program. The outcome
of these tests is reported with the rows.

**Second program.** A second program, written apart, repeats the simulated rows on 40,000 series
with its own seed. A disagreement beyond the intervals is reported before anything else.

**Reading, stated beforehand.** For each reading and each row with nothing changed: within the
yardstick of 10% or outside it. The rows with a step are each at their own false-claim rate and
rank nothing. The comparison at equal rates is B3.

## Row B3. Readings at equal false-claim rates

Table 3 of the note compares the readings each at its own rate (Limit 11).

- **Series.** Simulated, correlations 0, .2 and .5, weeks 26 + 12 and 12 + 8. For each case 40,000
  series with nothing changed, on which the readings are set (seed 17), and 20,000 other series,
  on which they are read (seed 18).
- **Windows.** The two-line rule keeps its screen. Every reading is set and read on the windows
  the two-line rule reads, the same windows for all. The share read is reported.
- **Target.** With nothing changed, a claim in either direction in 5% of those windows.
- **What is moved.** One setting of each reading, to the value at which its rate on the first set
  of series is nearest to 5%. For the two-line rule, its margin (0.25 in the note; it may come out
  negative), with the count and the screen unchanged. For the chart with limits, the multiple of
  the mean moving range (2.66 in the note). For the cumulative-sum chart, h, with k = 0.5. For the
  exponentially weighted chart, L, at lambda = 0.2 and at 0.3. For the regressions by ordinary
  least squares and by restricted maximum likelihood, the level of the test.
- **What is not moved.** The run alone, the run-chart rules and the chart with limits and run have
  settings in whole numbers and are not matched. They are read on the same series at their own
  settings, and their own rates are given. The Prais–Winsten regression is not in this row.
- **Read.** On the second set of series, with a step to the better of 0, 0.25, 0.5 and so on up to
  3 standard deviations, permanent from the start. For each reading and step: the share read as
  better. At step 0 also the rate in either direction, which shows how well the matching carried
  over; a reading whose rate there is outside 4% to 6% is marked.
- **Also at its own setting.** Every reading is read on the same series at its setting of the note
  or of B4. That is Table 3 over a range of steps.
- **Summaries.** For each reading and case: the smallest step read as better in 80% of windows,
  and in 50%, by a straight line between neighbouring steps; "over 3" where it is not reached.
- **A caution, written beforehand.** The settings are found on series whose correlation is known.
  A manager does not know it. The row says what each reading finds at a given rate. It does not
  say what a reading set in this way would do on a record of unknown correlation.
- **Reading, stated beforehand.** Within a case, one reading is said to find smaller steps than
  another only where its 80% step is lower by more than 0.25. Otherwise the two are reported as
  not separated. No ranking across cases is given. The two-line rule is used in the author's
  practice (Limit 12 of the note), and this criterion is fixed here so that it cannot be chosen
  after the curves are seen.

## Row B5. Changes of other shapes, and series with a season

The readings are the three of the note's Table 2 and those of B4, each at its own setting. Rates
are given on all windows and on the windows the two-line rule reads.

### B5a. A change that starts late, and a change that fades

- **Series.** Simulated, correlations 0 and .2, weeks 26 + 12 and 12 + 8, 20,000 a case (seed 19).
  Every shape is added to the same series.
- **Shapes,** each to the better and at most 1.5 standard deviations: no change; a step from the
  first week after, as in the note; a late step, with nothing in the first four weeks after the
  start and the full step from the fifth; a fading change, 1.5 in the first week after and halved
  every four weeks, which leaves 0.45 in the 8th week and 0.22 in the 12th.
- **Reported.** The share read as better for each shape; for "no change" also the rate of claims
  in either direction.
- **What the rows are.** For the late step, shares of a lasting change that is found. For the
  fading change, a reading of "better" says that there was a change and does not say that it is
  still there; the row is a share of claims and is not called power.
- **Known beforehand, and not known.** With four weeks of delay the two-line rule has at most 4
  changed weeks of 8, or 8 of 12, and needs 7 or 10. It can then read "better" only with the help
  of unchanged weeks, so its share is expected to be far below its share for the step. How much
  the other readings lose is not known.

### B5b. A yearly season

- **Series.** Simulated as above with a sine wave of 52 weeks added: correlations 0 and .2;
  height of the wave 0.5 and 1.0 standard deviations of the series without it; the point of the
  year at which a series begins drawn at random; weeks 26 + 12 and 12 + 8; 20,000 a case (seed 20).
- **Reported.** With nothing changed, the rate of claims in either direction. With a step of 1.5,
  the share read as better. The share of windows the two-line rule reads.
- **Known beforehand, and not known.** Across a window of 20 or 38 weeks a yearly wave is a slow
  bend. It raises the correlation of neighbouring weeks about a straight line, so the screen is
  expected to refuse more series than the 2.7% and 3.3% it refuses in Table 8 at a correlation of
  0. How the rates on the windows it still reads move is not known.
- **Reading, stated beforehand.** For each reading and case with nothing changed: within the
  yardstick of 10% or outside it.
- **Not in this row.** The public sets with their season removed (Limit 3). The sales series have
  52 weeks and the city series 104, too few to estimate a yearly season from the series
  themselves.

## Row B7. A start chosen from the past alone

The note's start after the worst month is the worst four weeks of a whole stretch, later weeks
included (Limit 13). A manager who acts in the week itself knows only the weeks so far.

- **Stretches and possible starts.** As in the note: stretches of the weeks before, plus 51, plus
  the weeks after; a possible start has the full weeks before behind it and the full weeks after
  ahead. Weeks 26 + 12 and 16 + 8. Simulated: correlations 0, .2, .5 and .8, 20,000 series a case
  (seed 21). Public sets: the stretches of the note's Tables 4 and 5, five a series, each read
  both ways round; the resampling has seed 22.
- **Selection (a), the worst month so far.** Going forward through the possible starts, the first
  one whose preceding four weeks have a total worse than every earlier run of four weeks in the
  stretch, counted from its first week.
- **Selection (b), a month over a threshold.** The first possible start whose preceding four weeks
  have an average worse than the average of all weeks of the stretch before those four, by at
  least one standard deviation of those earlier weeks.
- **No start.** A stretch in which no possible start meets the selection gives no window. The
  share of such stretches is reported.
- **For reference.** The note's selection, the worst of all possible starts, on the same
  stretches. On the public sets this repeats rows of Tables 4 and 5 and must equal them.
- **Readings.** Those of Tables 4 and 5: four weeks after against the four before; all weeks after
  against all before; the two-line rule with the four weeks left out of its lines and with them
  left in; the chart with limits, and with limits and run, likewise.
- **Reported.** For each selection and reading, the rate of "better" and of "worse"; for the
  two-line rule also the share of windows it reads and its rate on those windows.
- **Yardstick.** The note's for a start after a bad spell: a reading says "better" in at most 10%
  of cases with nothing changed.
- **Stated beforehand, so that it can fail.** For four weeks against four, Campbell's (1969)
  argument, that after the worst point so far the next is on average better, predicts a rate of
  "better" above 50% under both selections, at every correlation. The counting
  argument gives no bound here, so the rate is expected below that of the note's selection on the
  same stretches. If either is not so, it is reported as a failed expectation.
- **Reading, stated beforehand.** For the two-line rule and for each chart reading, with the weeks
  left out and with them left in: within the yardstick or outside it. Nothing is said beforehand
  about which selection gives the higher rate.

## Row B8. After the worst month, on the windows the rule reads

Table 5 of the note counts a refusal as no claim, and the two versions of the rule read different
shares of series.

- **Windows.** Those of Table 5: the same series, seeds and starts.
- **Reported.** For the two-line rule with the four weeks left out and with them left in: the rate
  of "better" on the windows that version reads, and on the windows both versions read; the
  shares read. Public sets: averaged within a series over its readable windows, then over series;
  a series with no readable window is left out and counted. The resampling has seed 24.
- **What the row is.** A tabulation of what the published result file already implies, with
  intervals and with the public rows averaged as the note averages them. Its simulated figures are
  known to rounding and are given in the list of what has been seen. It is not a test.
- **Reading, stated beforehand.** For each row: within the yardstick of 10% or outside it.

## Not declared here, and so not run

- A change of spread, and a drift beyond the two rows of Table 7 (Limit 9).
- Public series with their season removed (Limit 3).
- Methods that fit a time-series model, and the chart used as its tradition teaches, with a search
  for the cause and a check that the change lasts (Limit 10).
- A reading repeated every week for the readings of B4.
- On the set of interrupted series: a start after the worst month, the planning rows, and rows
  B3, B4, B5 and B7. That set is used for B1 and B6 only.

Each can be declared later, in a file of its own, before it is run.

## Rules

1. Every row above is reported whatever it shows: in the note if it is revised, and in any case in
   a results file in this repository.
2. No analysis of these data beyond the rows above is added afterwards. A further question needs a
   further declaration, dated before its run, and its rows are reported beside these and never in
   place of them.
3. A row that cannot be computed as declared (a variable that is missing, too few series) is
   reported as such. It is not redefined.
4. Any departure from this text is listed in the results with its reason.
5. A program found, after its run, to depart from this file is corrected and run again, and both
   outputs are reported.
