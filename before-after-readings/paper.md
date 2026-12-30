# Three Readings of One Weekly Figure Before and After a Change: A Note on False Claims

Dmitry Zharnikov

ORCID: 0009-0000-6893-9231

DOI: [10.5281/zenodo.25778376](https://doi.org/10.5281/zenodo.25778376)

Working Paper v1.0.0 – December 2026

## Abstract

A manager who changes a process and compares a weekly figure before and after meets three readings: the sign of two averages, a control chart read as a verdict, and a two-line rule from single-case research. Each is studied in its own literature. This note sets them side by side on simulated and public weekly series of 12 to 26 weeks before and 8 to 12 after, and names the published source of each column. Four rows are added that the sources do not give at these lengths. With nothing changed, the two-line rule claims a change in 0.7% to 4.6% of the simulated series it reads when neighbouring weeks correlate at .2 or less, and in 6.5% to 19.7% at .5 or more. Its screen against autocorrelation passes 74.3% of series with a true correlation of .5 when the record has 12 weeks. That four weeks after the worst month of a record look better than the four before is shown to follow from the selection alone. With 26 weeks before, the smallest change the rule finds stops falling after about 18 weeks. The note ranks no reading above another and claims no novelty beyond an open-source search.

**Keywords:** before-and-after comparison, regression to the mean, control chart, dual-criteria method, false positive rate, interrupted time series, autocorrelation, quality improvement

---

A manager changes something in a process, waits, and looks at a weekly figure: orders late, requests closed in time, items sold. Three readings of that figure are within reach. The first compares two averages. The second draws a control chart from the weeks before and looks for a week after that falls outside its limits. The third comes from single-case research, where a treatment is judged on one person's record: two lines are drawn from the weeks before, and the weeks after are counted against them.

Each reading has its own literature. Regression to the mean after an extreme value is described in evaluation research and epidemiology [@campbell-1969-reforms-experiments; @barnett-2005-regression-mean-what]. The false signals of a chart whose limits come from a short record are tabulated in industrial statistics [@quesenberry-1993-effect-sample-size; @jensen-2006-effects-parameter-estimation]. The error rates of the two-line rule are measured in behaviour analysis [@fisher-2003-visual-aids-structured; @lanovaz-2017-using-dual-criteria]. A manager reads none of them, and meets all three readings in one week.

This note puts the three on the same weekly series, at the lengths a manager has: 12 or 26 weeks before a change and 8 or 12 after. It reports how often each claims a change when nothing changed, and how often each finds a change that was put there. It makes three contributions, and each is modest.

1. **A side-by-side table with the source of each column** (Background; Results, first two subsections). The rates are replications of published results at new lengths. What an open-source search did not find is the three readings in one table.
2. **Four rows the sources do not give at these lengths** (Results): the two-line rule's rates on the series it agrees to read; its rates when the change was started after the worst month, with and without the remedy it carries; the share of autocorrelated series that pass its screen; and the smallest change it finds, by weeks before and weeks waited.
3. **A counting argument for four weeks against four** (Results, third subsection). After the worst month of a record, four weeks against the four before say "better" in 97.5% to 100% of cases. The note shows that this follows from how the start was chosen, on any series, and backs the argument with a count. The start is chosen looking back over the whole record; a start chosen from the past alone is a weaker selection and was not measured.

The note does not rank the readings, and it does not say which a manager should use. It claims no novelty beyond the search described below, which covered open sources only. Nobody outside the author's practice reviewed it before posting.

## Background

### The Three Readings

***The sign of two averages.*** The average of the weeks after is compared with the average of the weeks before, or the last four weeks with the next four. Lower is better or higher is better, and the sign of the difference is the verdict.

***A control chart read as a verdict.*** An individuals chart is drawn from the weeks before: a centre line at their average and limits at 2.66 times their mean moving range on either side [@guthrie-2020-nist-sematech-handbook]. A week after that lies beyond a limit on the better side is taken to show that the change worked. A second version also counts eight weeks in a row on one side of the centre line, one of the Western Electric rules as the same handbook lists them; the corresponding test of Nelson [-@nelson-1984-shewhart-control-chart] uses nine. The chart's own tradition teaches the first step of this reading and not the last. Limits are computed from a baseline and carried forward, and a later point outside them, or a run, is taken as a signal that the process has changed; where the signal coincides with a known and deliberate change, the chart is used to characterize its effect [@wheeler-2012-when-should-we; @benneyan-2003-statistical-process-control]. The same texts then ask for the cause to be established and for the change to be seen to last, and they hold that 20 to 30 baseline points are needed [@benneyan-2003-statistical-process-control]. The readings studied here stop at the signal and take it as the verdict that the change worked. They are labelled "read as a verdict" in every table.

That tradition also refuses the question this note puts to the chart. Deming held that rules for detecting special causes are not tests of a hypothesis that a system is stable [-@deming-1986-out-of-the, as quoted by Woodall]. Woodall [-@woodall-2000-controversies-contradictions-statistical] sets out the dispute, with Juran and Box on one side and Deming and Wheeler on the other, and places the resemblance to repeated testing in the monitoring of a process whose limits are already fixed. A rate of false claims is therefore a statistician's measure of the reading. It is used here because the reading is offered to a manager as an answer to "did it work", and an answer of that kind has an error rate.

***The two-line rule.*** The average line and the least-squares trend line of the weeks before are extended over the weeks after. A week after counts when it lies beyond both lines by 0.25 standard deviations of the weeks before. A change is claimed when the count reaches the smallest number that tosses of a fair coin reach with probability at most .05: 7 of 8 weeks, 10 of 12. This is the conservative dual-criteria method of Fisher, Kelley and Lomas [-@fisher-2003-visual-aids-structured]. The version studied here adds three things, which the Method section states in full.

### What Is Already Known About Each Column

Table 1 names, for each column of the tables below, the published result it repeats. The two closest works are discussed after it.

**Table 1.** Each Column Repeats a Published Result; the Arrangement Was Not Found.

| Reading or condition | Published result | Source | What the source does not cover |
|---|---|---|---|
| Two-line rule, nothing changed | Type I error near or under 5% on simulated autocorrelated series | Fisher, Kelley and Lomas [-@fisher-2003-visual-aids-structured]ᵃ | Phases of 12 to 26 points; a chart; a start chosen after a bad spell |
| Two-line rule, real series | False positives by phase length on 16,927 datasets from published graphs, and on unpublished clinical baselines | Lanovaz, Huxley and Dufour [-@lanovaz-2017-using-dual-criteria]ᵃ; Falligant et al. [-@falligant-2020-using-dual-criteria]ᵃ | Operational or business series |
| Two-line rule, longer phase after | Ten points after against five raised Type I error from 3.0% to 5.9% and left power at 49.8% against 49.2% with a fixed baseline | Lanovaz and Primiani [-@lanovaz-2023-waiting-baseline-stability]ᵇ | Phases after of 8 to 26 points |
| Chart, limits from a short record | About 300 values are needed before estimated limits perform like known ones | Quesenberry [-@quesenberry-1993-effect-sample-size]ᵃ; reviewed by Jensen et al. [-@jensen-2006-effects-parameter-estimation]ᵃ | A window of 8 or 12 weeks read as a verdict |
| Chart, autocorrelated values | Moving-range limits do poorly on correlated values; positive autocorrelation raises false alarms | Cryer and Ryan [-@cryer-1990-estimation-sigma-x]ᵃ; Maragah and Woodall [-@maragah-1992-effect-autocorrelation-retrospective]ᵃ; Alwan [-@alwan-1992-effects-autocorrelation-control]ᵃ | The same |
| Chart, run rules added | With known limits, eight in a row lowers the in-control run length from 370 points to 153 | Champ and Woodall [-@champ-1987-exact-results-shewhart]ᵇ | Estimated limits |
| Chart rules on short series | Sensitivity and specificity on 10 to 40 points | Anhøj and Wentzel-Larsen [-@anhj-2018-sense-sensibility-diagnostic]ᵇ | Centre and spread are taken as known |
| Start after an extreme | A reform after an exceptionally bad year is followed by a better one through instability alone | Campbell [-@campbell-1969-reforms-experiments]ᵇ; Morton and Torgerson [-@morton-2003-effect-regression-mean]ᵇ; Barnett, van der Pols and Dobson [-@barnett-2005-regression-mean-what]ᵃ | Rates for a chart or a two-line rule under that selection |
| Start after an extreme, firms | A 5% test rejects in 77.9% to 88.8% of samples from the lowest tenth of past performance; in 4.6% to 4.8% when matched on it | Barber and Lyon [-@barber-1996-detecting-abnormal-operating]ᵇ | The weekly record of one process |
| Short-record autocorrelation | Biased when a mean and a trend are fitted first; every method tried underestimates it, most under 24 points | Marriott and Pope [-@marriott-1954-bias-estimation-autocorrelations]ᵃ; Huitema and McKean [-@huitema-1991-autocorrelation-estimation-inference]ᵃ; Turner et al. [-@turner-2021-evaluation-statistical-methods]ᵇ | Its effect on a screen at .3 |
| Placebo starts on real series | Laws never passed show an effect at the 5% level for up to 45% of them | Bertrand, Duflo and Mullainathan [-@bertrand-2004-how-much-should]ᵃ | Chart-reading rules; one series with no comparison series |

*Notes*: ᵃ Read in the abstract; for Marriott and Pope, in the opening lines of the paper; for Bertrand, Duflo and Mullainathan, the design was also read in the working-paper version of 2001. ᵇ Read in the open full text; for Campbell, pages 409 to 416; for Barber and Lyon, pages 359 to 383 (their Table 8). Quesenberry adds that with estimated limits false alarms after short runs increase; Maragah and Woodall, that negative autocorrelation widens the limits; Champ and Woodall, that four rules together lower the run length to 92; Alwan's abstract says that the risks of false positive and false negative signals are derived and gives no direction. The marks say how far each source was read, because several sit behind a paywall and no subscription database was used. The sources first cited from the bibliographic record alone were opened on 30 December 2026, after the first posting, and the wording of seven rows was brought to what the sources say.

***The closest work in method.*** Fisher, Kelley and Lomas [-@fisher-2003-visual-aids-structured] already ran the design used here: simulated series with autocorrelation, a step of known size, Type I error and power, and the two-line rule against other readings. Their other readings were the split-middle method and two statistical methods for time series, and their phases were short: 5 or 10 points each, by later accounts of the study. What this note adds to their table is a chart, the sign reading, phases of the length of a quarter or half a year, and a start chosen after a bad spell. Wolfe and Ferron [-@wolfe-2026-type-i-error] review Type I error across the methods of single-case research. Type I error above 5% has been reported for the rule in some conditions, for example 5.9% with ten points after a fixed baseline [@lanovaz-2023-waiting-baseline-stability]; the rates below on series with high autocorrelation are of that kind.

***The closest work in arrangement.*** The software of Auerbach and Zeitlin [-@auerbach-2021-ssd-r] for single-subject data offers tests of phase means, control charts including the individuals chart, and the conservative dual-criteria rule in one package for judging a single series before and after; its manual was read, the book was not. Orme and Cox [-@orme-2001-analyzing-single-subject] had proposed control charts for single-subject data, and Pfadt and Wheeler [-@pfadt-1995-using-statistical-process] had brought control charts into the journal that later published the two-line rule. These works put the readings side by side as tools. No rates for them on the same series were found there.

***Charts against regression.*** In quality improvement the comparison usually drawn is between a control chart and segmented regression of an interrupted series [@fretheim-2015-statistical-process-control; @andersson-hagiwara-2016-interrupted-time-series], each on one worked example. Regression methods have their own simulation and empirical literature [@turner-2021-evaluation-statistical-methods; @turner-2021-comparison-six-statistical; @zhang-2011-simulation-based-power]. No regression method is run here. Improvement teams are also taught run-chart rules, which count runs about the median and have published rates [@perla-2011-run-chart-simple; @anhj-2014-run-charts-revisited]. Anhøj [-@anhj-2015-diagnostic-value-run] compared three sets of such rules on simulated series with a median from 6, 12 or 18 baseline points and as many points after, with and without a shift of two standard deviations, which is the design used here at nearly the same lengths, on independent values. Those rules are not run here either, and the chart readings below should not be taken for them. Benneyan, Lloyd and Plsek [-@benneyan-2003-statistical-process-control] set out how charts are meant to be used in that field.

***Methods that fit a model.*** A single series before and after a change can also be judged by fitting a model to it: intervention analysis, which models the dependence of the series and estimates the change as a term of the model [@box-1975-intervention-analysis-applications], and structural time-series models, which forecast what the series would have done and take the difference [@brodersen-2015-inferring-causal-impact]. They need software and, for the second, usually other series that the change did not touch. They are outside this note, which is about readings a person can make on the chart.

### What an Open Search Did Not Find

The search was made on 28 and 29 December 2026: general web search, Europe PMC, and five search-grounded queries to a language model, each of whose leads was then checked against Crossref or DataCite before being used. It covered interrupted time series, single-case designs, control and run charts on few points, regression to the mean in performance data, and placebo dates on business series. No subscription database was searched. It did not find a table that gives rates for the sign reading, a chart read as a verdict and the two-line rule together, for one series read before and after a change. This is a statement about that search. A reader with access to the industrial-statistics or single-case literature behind a paywall may know of one.

## Method

### The Two-Line Rule in Full

The rule reads a weekly series in which lower is better (for a figure where higher is better the signs are reversed). Its parameters are fixed in one file of the companion code, `parameters.json`.

1. *Lines.* The average $m$ and the least-squares slope $b$ of the weeks before are computed. The average line is level at $m$. The trend line passes through $m$ at the middle of the weeks before with slope $b$ and is extended over the weeks after.
2. *Margin.* $s$ is the standard deviation of the weeks before. A week after counts as better when its value is below both lines by more than $0.25s$, and as worse when it is above both by more than $0.25s$.
3. *Count.* With $n$ weeks after, the count needed is the smallest $k$ for which $P(X \ge k) \le .05$ when $X$ is binomial with $n$ trials and probability one half. The reading is "better" when the better count reaches $k$, "worse" when the worse count does, and otherwise "not told apart from ordinary variation".
4. *Minimum lengths.* No reading is made with fewer than 12 weeks before or 8 after.
5. *Screen.* The lag-1 correlation of the weeks before is computed on their residuals from the trend line. If it exceeds .3, no reading is made, on the ground that a slow drift would otherwise be read as an effect.
6. *Bad spell.* If the change was started after a run of bad weeks, or it is not known whether it was, the last 4 weeks before the start are left out of the lines, so at least 16 weeks before are needed.
7. *Volume.* No reading is made when the figure counts fewer than one item a week on average.

Steps 1 to 3 are the published method. Steps 4 to 7 are additions made in the author's advisory practice, where the rule is used to judge whether a change improved a client's figure. The limit of .3 in step 5 and the minimum in step 7 were chosen after their effect was seen and were not tested on fresh data.

The rule also answers a question before the change starts: how large a steady change it would find. A planning function draws simulated series with a lag-1 correlation of .2 until 2,000 have passed the screen, and reports the step, in standard deviations of the weeks before, that the rule reads as better in 80% of them.

### The Chart Readings and the Sign Reading

The chart's centre line is the average of the weeks before and its limits are 2.66 times their mean moving range away. "Chart, limits" says better when at least one week after lies beyond the limit on the better side, and worse likewise; both can happen in one window. "Chart, limits and run" also counts eight weeks after in a row on one side of the centre line. For twelve independent weeks and known limits the first reading would give a false signal in $1 - (1 - .0027)^{12} = .032$, or 3.2%, of cases, and for eight weeks in 2.1%. The sign reading compares the averages of all weeks after and all weeks before, and separately the four weeks after with the four before.

### Series and Starts

***Simulated series.*** First-order autoregressive, normal, with a lag-1 correlation $r$ of 0, .2, .5 or .8 and unit variance; 2,000 series per case. A real change is a permanent step of 1.5 standard deviations to the better from the start onward. A second program, written apart from the first with other code and another seed, draws 40,000 series per case for the main rows.

***City requests.*** The share of New York City service requests closed within 7 days, by week and type of request, for the 104 weeks from 2 January 2023 [@nyc-2026-311-service-requests]. Seventy-three types have a request in every week, at least 10 a week on average, and between 5% and 95% closed within 7 days. Their lag-1 correlations have quartiles .34, .46 and .69.

***Product sales.*** Items sold a week over 52 weeks for 811 products [@tan-2014-sales-transactions-weekly]; the 547 that sell at least one item a week on average are read. This is step 7 of the rule applied to whole series; the simulated series do not exercise that step. Their lag-1 correlations have quartiles −.05, .06 and .17.

Both public sets are read both ways round, as if lower were better and as if higher were, and the two are averaged. Neither is known to be free of real changes, and the series of one set share a calendar. Their rates are reported as rates of claims and are not error rates.

***Starts.*** A *random start* treats a randomly drawn week as the start of a change that did not happen, after the laws that were never passed of Bertrand, Duflo and Mullainathan [-@bertrand-2004-how-much-should], who give such laws to random states and years; only the random date carries over to a single series. Each public series gives 10 random starts, drawn with replacement and read both ways, 20 windows. A *start after the worst month* takes a stretch of the series, lists every week that could be a start, and picks the one whose preceding four weeks have the worst total. The choice uses the whole stretch, the weeks after the chosen start included: it is the choice of someone who looks back over a record and picks its worst month. A manager who acts in the week itself knows only the weeks so far, and that weaker selection is not run (Limits). Simulated and city stretches allow 52 possible starts; the sales series are 52 weeks long, which leaves 15 at 26 weeks before and 12 after and 29 at 16 and 8. Each public series gives five stretches read both ways, 10 windows; a sales series is its own only stretch, so its 10 windows are two distinct windows counted five times. Under this start the two-line rule is run twice, with the four weeks left out of its lines (step 6) and with them left in, and the chart likewise. Windows are 26 weeks before and 12 after, and 12 and 8; under the start after the worst month the shorter window has 16 weeks before, so that 12 remain when four are left out.

For a simulated case the interval given is the Wilson score interval for a proportion. For a public set each series contributes the average over its windows, and the interval resamples whole series 500 times.

### What Was Fixed Before the First Run, and What Was Added After

The readings, the filters on the public sets and one yardstick were written into the first program before its first run on 28 December 2026: a reading is acceptable when, with nothing changed, it claims a change in either direction in at most 10% of cases from a random start, and says better in at most 10% after the worst month. The 10% is a working limit with no external grounding. Nothing was registered publicly, so these rows are not called pre-registered. They are the confirmatory part of the note in the weak sense that the program preceded its results.

Four rows were added on 29 December after the first results had been seen and a critical reading of the first tables, made with a language model, had named what they lacked: the count behind the worst-month comparison; the two-line rule with the four weeks left in; every reading on the windows the rule agrees to read; and the share of series that pass the screen. They were declared in a dated file, committed to the author's working repository before the programs were rerun, with the statement that each would be reported whatever it showed; a copy is published with the code. The fourth could already be read from a column of the first results and the declaration says so. These rows are exploratory. One comparison of the first version was removed: a chart with limits widened until it claimed as seldom as the two-line rule, which is a weak detector of a steady step by construction.

An AI assistant wrote and ran the programs under the author's direction and searched the literature; the Acknowledgments give the detail. After the first posting, on 30 December 2026, a session of the assistant that had not written the note read it against the programs and opened the tabled sources. The changes that followed are named where they occur: a label, several readings of the tables, the wording of Table 1 and the intervals of simulated rows. No rate changed.

## Results

### Nothing Changed, Start at a Random Week

The sign reading always claims something: two averages differ. On simulated series with $r$ = 0 it says "better" in 50.2% of cases over all weeks [48.1, 52.4] and in 50.7% for four weeks against four [48.5, 52.9].

Table 2 gives the other readings. The two-line rule is shown twice: over all windows, where a refusal to read counts as no claim, and over the windows it agrees to read.

**Table 2.** With Nothing Changed, the Two-Line Rule Stays Under 5% on Simulated Series Whose Neighbouring Weeks Correlate Weakly, and Not on the Series It Reads Where They Correlate Strongly.

| Series | Weeks | Two-line rule, all windows | Windows it reads | Two-line rule, windows it reads | Chart, limitsᵃ | Chart, limits and run |
|---|---|---|---|---|---|---|
| Simulated, $r$ = 0 | 26 + 12 | 0.7 | 97.3 | 0.7 | 10.1 | 13.2 |
| Simulated, $r$ = 0 | 12 + 8 | 2.2 | 96.7 | 2.3 | 12.5 | 14.2 |
| Simulated, $r$ = .2 | 26 + 12 | 1.1 | 87.0 | 1.2 | 16.7 | 22.8 |
| Simulated, $r$ = .2 | 12 + 8 | 4.2 | 90.2 | 4.6 | 18.0 | 21.1 |
| Simulated, $r$ = .5 | 26 + 12 | 2.8 | 43.0 | 6.5 | 39.2 | 48.1 |
| Simulated, $r$ = .5 | 12 + 8 | 8.2 | 74.3 | 11.0 | 33.9 | 39.9 |
| Simulated, $r$ = .8 | 26 + 12 | 2.3 | 11.7 | 19.7 | 74.7 | 81.3 |
| Simulated, $r$ = .8 | 12 + 8 | 11.0 | 56.6 | 19.4 | 60.7 | 65.8 |
| City requests | 26 + 12 | 9.2 [6.7, 11.5] | 62.6 | 16.8 [12.0, 21.7] | 49.5 [43.0, 55.5] | 63.8 [58.4, 70.5] |
| City requests | 12 + 8 | 13.2 [10.7, 15.8] | 84.9 | 16.5 [13.1, 19.9] | 39.9 [34.4, 45.2] | 48.4 [43.4, 54.2] |
| Product sales | 26 + 12 | 4.8 [4.0, 5.7] | 91.7 | 7.3 [5.9, 9.1] | 11.0 [9.2, 13.1] | 24.4 [22.0, 26.8] |
| Product sales | 12 + 8 | 6.4 [5.7, 7.3] | 94.4 | 7.0 [6.1, 7.9] | 18.6 [17.1, 20.2] | 24.5 [22.7, 26.3] |

*Notes*: ᵃ One week beyond a limit read as a verdict on the change; the chart's tradition takes it as a signal whose cause is then to be found (Background). Percentage of windows in which a change is claimed in either direction; weeks are before + after. Simulated: 2,000 series per row; a 95% interval reaches at most 2.2 points either side, except in the column for the windows the rule reads at $r$ of .5 and .8, which rests on 859, 1,486, 234 and 1,132 series: 6.5 [5.1, 8.4], 11.0 [9.5, 12.7], 19.7 [15.1, 25.2] and 19.4 [17.2, 21.8]. Public sets: 73 and 547 series, 20 windows each, [95% interval, whole series resampled]. "Windows it reads" is the percentage of windows on which the two-line rule makes a reading. The public rows are not error rates.

On simulated series with $r$ of 0 or .2 the two-line rule claims a change in 0.7% to 4.2% of cases, and in 0.7% to 4.6% of those it reads. The second program gives 0.9%, 2.9%, 2.0% and 4.6% for the same four rows on 40,000 series each. Its figures are the better estimates: the eight simulated cases of the first program start from one seed, and at $r$ = .2 with 26 + 12 weeks its 1.1% [0.7, 1.6] lies below the larger run. Both programs put all four rows under 5%. At $r$ = .5 and .8 the rule's rate over all windows stays low because it refuses most of them: on the windows it reads it claims a change in 6.5% to 19.7%, and three of those four rows are over the 10% yardstick. On the city set, whose series are strongly autocorrelated, it claims a change in 16.8% and 16.5% of the windows it reads.

The chart read from one week beyond a limit claims a change in 10.1% to 18.0% of simulated cases at $r$ of 0 or .2, against 3.2% for known limits and twelve weeks, and 2.1% for eight. The second program gives 8.9% to 17.0%.

### A Real Change of 1.5 Standard Deviations

Table 3 gives the share of windows read as better after a step of 1.5 standard deviations was added. On simulated series the two-line rule finds the step in 49.0% to 69.3% of cases counted over all windows and in 54.3% to 71.3% of those it reads. The chart with limits alone finds it in 47.6% to 70.5%, and with the run added in 74.6% to 89.9%, each at its false-claim rate from Table 2. On the city set the two-line rule finds the step in half or fewer of the windows it reads.

**Table 3.** A Step of 1.5 Standard Deviations Is Read as Better in About a Third to Nine Tenths of Cases, Each Reading at Its Own False-Claim Rate.

| Series | Weeks | Two-line rule, all | Two-line rule, read | Chart, limits, allᵃ | Chart, limits, readᵃ | Chart, limits and run, all | Chart, limits and run, read |
|---|---|---|---|---|---|---|---|
| Simulated, $r$ = 0 | 26 + 12 | 69.3 | 71.3 | 57.8 | 56.8 | 86.0 | 85.6 |
| Simulated, $r$ = 0 | 12 + 8 | 54.3 | 56.2 | 47.6 | 46.4 | 74.6 | 74.0 |
| Simulated, $r$ = .2 | 26 + 12 | 58.8 | 67.6 | 70.5 | 68.2 | 89.9 | 89.3 |
| Simulated, $r$ = .2 | 12 + 8 | 49.0 | 54.3 | 58.5 | 56.7 | 78.0 | 77.3 |
| City requests | 26 + 12 | 31.7 | 50.0 | 71.2 | 65.4 | 83.2 | 78.3 |
| City requests | 12 + 8 | 37.7 | 44.5 | 59.0 | 57.5 | 72.6 | 72.0 |
| Product sales | 26 + 12 | 52.6 | 57.0 | 52.6 | 51.4 | 81.6 | 80.8 |
| Product sales | 12 + 8 | 46.3 | 49.0 | 46.9 | 45.6 | 71.4 | 70.6 |

*Notes*: ᵃ One week beyond a limit read as a verdict on the change (Background). Percentage of windows read as better after a step of 1.5 standard deviations to the better (public sets: 1.5 times the spread about a straight line through the window). "All" counts a refusal of the two-line rule as not found; "read" keeps only the windows it reads, for every reading. The columns are not at equal false-claim rates (Table 2) and are not a ranking.

### After the Worst Month, a Counting Argument

Suppose the change is started in the week that follows the worst four weeks among the possible starts. Write $W(t)$ for the total of the four weeks before a possible start $t$, and let $s$ be the start chosen, so that $W(s) \ge W(t)$ for every possible $t$ (lower is better). The four weeks after $s$ are the four weeks before $s + 4$. If $s + 4$ is itself a possible start, then $W(s + 4) \le W(s)$: the four weeks after cannot be worse than the four before, whatever the series. Only when $s$ is one of the last four possible starts is $s + 4$ outside the list, and only then can the comparison come out worse.

So four weeks against four say "better", or equal, for every start away from that edge. The rate observed is a property of the selection. It is not an estimate of anything about the series, and it would be the same for a figure that cannot be improved at all. The argument needs the later starts to be on the list. If the start is the worst month so far, with nothing known of the weeks to come, a later month can be worse still, and the argument gives no bound.

**Table 4.** Away From the Last Four Possible Starts, No Window Is Worse After Than Before.

| Series | Weeks | Windows away from the edge | Start at the edge | Better, away from the edge | Equal, away from the edge | Worse, away from the edge (windows) | Better, at the edge | Better, all windows |
|---|---|---|---|---|---|---|---|---|
| Simulated, $r$ = 0 | 26 + 12 | 1850 | 7.5 | 100.0 | 0.0 | 0 | 99.3 | 100.0 |
| Simulated, $r$ = 0 | 16 + 8 | 1827 | 8.6 | 100.0 | 0.0 | 0 | 97.7 | 99.8 |
| Simulated, $r$ = .2 | 26 + 12 | 1840 | 8.0 | 100.0 | 0.0 | 0 | 96.9 | 99.8 |
| Simulated, $r$ = .2 | 16 + 8 | 1816 | 9.2 | 100.0 | 0.0 | 0 | 97.3 | 99.8 |
| Simulated, $r$ = .5 | 26 + 12 | 1835 | 8.2 | 100.0 | 0.0 | 0 | 94.5 | 99.6 |
| Simulated, $r$ = .5 | 16 + 8 | 1796 | 10.2 | 100.0 | 0.0 | 0 | 95.6 | 99.6 |
| Simulated, $r$ = .8 | 26 + 12 | 1798 | 10.1 | 100.0 | 0.0 | 0 | 83.2 | 98.3 |
| Simulated, $r$ = .8 | 16 + 8 | 1776 | 11.2 | 100.0 | 0.0 | 0 | 79.9 | 97.8 |
| City requests | 26 + 12 | 661 | 9.5 | 99.2 | 0.8 | 0 | 89.9 | 98.4 |
| City requests | 16 + 8 | 643 | 11.9 | 99.2 | 0.8 | 0 | 85.1 | 97.5 |
| Product sales | 26 + 12 | 4580 | 16.3 | 98.9 | 1.1 | 0 | 92.7 | 97.9 |
| Product sales | 16 + 8 | 5015 | 8.3 | 99.2 | 0.8 | 0 | 95.6 | 98.9 |

*Notes*: Four weeks after against the four weeks before, start after the worst four weeks. "Edge": the start is one of the last four possible starts. Percentages except the two columns of window counts. Of 25,437 windows away from the edge, none is worse (each sales window is counted five times); the public sets have ties because their values are counts and shares. At the edge the rate is ordinary regression to the mean, which weakens as neighbouring weeks correlate more.

The count agrees with the argument in every row. The expectation was written down before the count was run.

What the selection does to the two stricter readings is not settled by counting, and Table 5 measures it.

With the four weeks left out, the two-line rule says "better" in 0.5% to 6.4% of simulated cases and 4.4% to 8.3% of public windows. With them left in, the rate is higher in every row, by a factor of 1.4 to 5. Counted over all windows it stays within 10% on every simulated row, the highest being 9.8% [8.5, 11.1], and is above 10% on three of the four public rows, with an interval clear of 10% on one of them.

These rates count a refusal as no claim, and the two versions do not read the same series: with the weeks left in, the lines rest on four more weeks and the screen passes fewer series. At $r$ = .5 the rule reads 35.0% and 59.4% of series with the weeks left in, against 57.3% and 80.4% with them left out; at .8 it reads 10.8% and 40.0%, against 21.1% and 62.3% (column `read` of `added_r1.csv`). As in Table 2, a low rate over all windows at these correlations is partly a count of refusals. The rate on the windows read is not tabulated here.

**Table 5.** After the Worst Month, Leaving the Four Weeks Out Lowers False "Better" for Every Reading; the Two-Line Rule With Them Left In Is Above 10% on Three of Four Public Rows.

| Series | Weeks | Two-line rule, left out | Two-line rule, left in | Chart, limits, left outᵃ | Chart, limits, left inᵃ | Chart, limits and run, left out | Chart, limits and run, left in |
|---|---|---|---|---|---|---|---|
| Simulated, $r$ = 0 | 26 + 12 | 0.5 | 1.8 | 5.1 | 6.0 | 6.5 | 9.4 |
| Simulated, $r$ = 0 | 16 + 8 | 0.9 | 4.3 | 5.5 | 6.6 | 6.0 | 8.5 |
| Simulated, $r$ = .2 | 26 + 12 | 0.8 | 3.1 | 8.1 | 11.1 | 10.5 | 15.8 |
| Simulated, $r$ = .2 | 16 + 8 | 1.4 | 7.1 | 8.0 | 11.5 | 9.0 | 14.6 |
| Simulated, $r$ = .5 | 26 + 12 | 1.9 | 3.2 | 19.4 | 25.4 | 23.6 | 32.7 |
| Simulated, $r$ = .5 | 16 + 8 | 4.1 | 9.8 | 15.9 | 22.7 | 17.9 | 26.6 |
| Simulated, $r$ = .8 | 26 + 12 | 1.9 | 2.6 | 33.1 | 42.4 | 37.0 | 48.0 |
| Simulated, $r$ = .8 | 16 + 8 | 6.4 | 9.6 | 28.2 | 39.1 | 29.6 | 41.6 |
| City requests | 26 + 12 | 4.4 [1.6, 7.8] | 7.8 [4.7, 12.7] | 13.6 [9.3, 18.4] | 14.9 [10.0, 20.4] | 17.7 [12.7, 23.3] | 23.7 [17.7, 30.3] |
| City requests | 16 + 8 | 4.9 [2.5, 7.8] | 12.6 [8.2, 17.9] | 17.4 [11.9, 21.9] | 23.4 [17.9, 28.9] | 20.1 [14.9, 24.8] | 28.9 [22.9, 35.3] |
| Product sales | 26 + 12 | 8.3 [6.8, 10.0] | 11.5 [9.8, 13.2] | 7.4 [5.9, 9.0] | 8.2 [6.7, 9.9] | 18.0 [16.1, 20.2] | 21.0 [18.8, 23.0] |
| Product sales | 16 + 8 | 6.1 [4.7, 7.7] | 14.0 [12.0, 15.9] | 9.4 [7.9, 11.2] | 10.1 [8.3, 11.9] | 14.0 [12.0, 15.8] | 17.5 [15.3, 19.7] |

*Notes*: ᵃ One week beyond a limit read as a verdict on the change (Background). Percentage of windows read as better with nothing changed, start after the worst four weeks. "Left out": the four weeks before the start are not used for the lines or the limits. Rates count a refusal of the two-line rule as no claim, and its two versions read different shares of series (text). Public sets: 10 windows per series, [95% interval, whole series resampled]; not error rates.


### How Large a Change, and How Long to Wait

Before a change starts, the weeks before are enough to say how large a steady change the rule could show. Table 6 gives the smallest step it reads as better in 80% of simulated series. With 26 weeks before, the size falls from 1.90 at 8 weeks after to 1.57 at 18 and is 1.55 at 26. With 12 weeks before it is lowest at 13 weeks after and higher at 26 than at 8. With 52 weeks before it falls throughout, from 1.73 to 1.22.

**Table 6.** The Smallest Step the Two-Line Rule Finds 8 Times in 10 Stops Falling After About 18 Weeks With 26 Weeks Before, and Rises With 12.

| Weeks before | 8 weeks after | 12 weeks after | 13 weeks after | 18 weeks after | 23 weeks after | 26 weeks after |
|---|---|---|---|---|---|---|
| 12 | 2.37 | 2.41 | 2.22 | 2.30 | 2.47 | 2.62 |
| 26 | 1.90 | 1.84 | 1.65 | 1.57 | 1.54 | 1.55 |
| 52 | 1.73 | 1.64 | 1.42 | 1.28 | 1.23 | 1.22 |

*Notes*: In standard deviations of the weeks before; 2,000 simulated series per row with $r$ = .2 that pass the screen. The size moves in steps because the count needed does: 10 of 12 weeks and 10 of 13. The second program gives 1.83 for 26 + 12, 1.53 for 26 + 18 and 2.34 for 12 + 8.

A step of the size in Table 6 was then added to series the size had not been worked out on (Table 7). It is found in 76.8% to 87.4% of cases where neighbouring weeks correlate at 0 or .2, skewed values and a drift to the better included, and in 79.0% to 82.4% on the sales set. It is found in 62.2% to 73.3% at a correlation of .5 and on the city set, and in about 60% with 26 weeks before and a slow drift to the worse.

**Table 7.** A Step of the Planned Size Is Found About 8 Times in 10 Where Neighbouring Weeks Correlate Weakly, and Less Often Elsewhere.

| Series | 26 + 12 | 26 + 18 | 12 + 8 |
|---|---|---|---|
| Normal, $r$ = 0 | 83.3 | 87.4 | 85.3 |
| Normal, $r$ = .2 | 77.9 | 81.9 | 81.7 |
| Skewed, $r$ = .2 | 77.0 | 84.9 | 76.8 |
| Drift to the better, 0.03 spreads a week | 84.6 | 86.6 | 84.4 |
| Product sales | 80.7 | 79.0 | 82.4 |
| Normal, $r$ = .5 | 65.0 | 69.0 | 72.4 |
| City requests | 64.4 | 62.2 | 73.3 |
| Drift to the worse, 0.03 spreads a week | 59.6 | 59.5 | 77.2 |

*Notes*: Percentage of readable windows in which a step of the planned size is read as better; the plan aims at 80. Simulated rows: 2,000 series each before the screen. Skewed: log-normal. Drift: a steady trend of 0.03 standard deviations a week across the whole window.

The last row added is the share of simulated series that pass the rule's screen (Table 8). At a true correlation of .5 the screen passes 43.0% of series when the record has 26 weeks and 74.3% when it has 12; at .8 it passes 11.7% and 56.6%.

**Table 8.** The Screen at .3 Passes Three Quarters of Series With a True Correlation of .5 When the Record Has 12 Weeks.

| True correlation of neighbouring weeks | 26 weeks before | 12 weeks before |
|---|---|---|
| 0 | 97.3 | 96.7 |
| .2 | 87.0 | 90.2 |
| .5 | 43.0 | 74.3 |
| .8 | 11.7 | 56.6 |

*Notes*: Percentage of 2,000 simulated series whose weeks before have an estimated lag-1 correlation of at most .3, so that the two-line rule reads them.

### Companion Computation Scripts

Every number above is produced by the programs published with the note, under an MIT licence, at <https://github.com/spectralbranding/orgschema-lab-papers>, in the folder `before-after-readings`. From that folder, `./reproduce.sh` runs them in order: `study.py` (Tables 2, 3 and 5, the sign reading and Table 7), `added.py` (the four added rows: Table 4, the two-line columns of Table 5, the "read" columns of Tables 2 and 3, and Table 8), `planning.py` (Table 6) and `check.py` (the second program). `emit_tables.py` writes Tables 2 to 8 from the result files, cell for cell. The first three use the Python standard library only; all seeds are fixed in the code; the run takes about five minutes. The copied programs reproduced the results of 28 December row for row, and reruns from the fixed data extract, one of them in a fresh clone, reproduced the result files byte for byte. Since the first posting the intervals of the simulated rows have been recomputed as Wilson intervals; no rate changed.

## Discussion

### What the Tables Do and Do Not Say

***The comparison a manager makes first is decided before the data are looked at.*** A change is rarely started in an ordinary week. It is started because the last month was bad. When that month is the worst of a record looked back on, four weeks against four cannot come out worse except at the edge of the record. Regression to the mean is the usual name for the effect [@campbell-1969-reforms-experiments; @morton-2003-effect-regression-mean], and the counting argument is the form it takes when the start is the worst of a list. A manager who acts in the week itself has chosen less strictly, by the worst month so far or by a month that was bad enough. Campbell [-@campbell-1969-reforms-experiments] put that case in one sentence: take the point that is the highest so far, and the next will on average be lower. For that choice the comparison leans toward "better" and is not decided; how far it leans was not measured here. The practical reading is narrow: after a start chosen as the worst of a record, a "better" from that comparison carries next to no information about the change.

***The two-line rule behaves as its literature says, inside the conditions its literature studied.*** Under 5% false claims at low autocorrelation is the published result for the method [@fisher-2003-visual-aids-structured; @lanovaz-2017-using-dual-criteria; @falligant-2020-using-dual-criteria], here repeated with 12 and 26 weeks before. The rule's own screen does not extend that result to autocorrelated series. A lag-1 correlation estimated from 12 detrended weeks runs low. Marriott and Pope [-@marriott-1954-bias-estimation-autocorrelations] took up the bias of autocorrelations estimated from residuals after a mean and a trend are fitted, Huitema and McKean [-@huitema-1991-autocorrelation-estimation-inference] studied the estimators in small samples, and Turner et al. [-@turner-2021-evaluation-statistical-methods] found autocorrelation underestimated by every method they tried, most of all in series of fewer than 24 points. Table 8 measures what this does to a limit of .3. Where the screen lets such a series through, the rule claims a change in 6.5% to 19.7% of the windows it reads. A reader of the rule's verdict on a figure that moves slowly should expect that rate, and should not expect the screen to have removed it.

***Leaving out the weeks that triggered the change does its work, and on weakly autocorrelated series the rule without it stays within the yardstick.*** Both halves of that sentence were open before the row was run. At a correlation of .5 or more the low rates with the weeks left in rest largely on refusals, as in Table 2, and say little about the rule. The second half has an explanation in the rule's construction: a week counts only when it lies beyond both lines, and four bad weeks at the end of the record tilt the trend line toward "worse" while moving the average line little, so the average line still has to be cleared. Lanovaz and Primiani [-@lanovaz-2023-waiting-baseline-stability] studied the opposite selection, in which the start waits for a stable baseline. Cecil et al. [-@cecil-2018-investigating-association-alerts], on mortality alerts raised by a control chart, asked for the role of regression to the mean in chart-triggered action to be explored by simulation; Table 5 is a small instance for a single before-and-after reading and is not a study of an alert system.

***"Wait longer" is not advice for this rule.*** With 26 weeks before, weeks after beyond about 18 add almost nothing, and with 12 before they cost. Lanovaz and Primiani [-@lanovaz-2023-waiting-baseline-stability] found the same direction between 5 and 10 points after, and Manolov, Solanas and Sierra [-@manolov-2019-extrapolating-baseline-trend] describe the cause: a trend line carried further from the points it was drawn from. This is a property of a rule that extrapolates a line. It is not a property of before-and-after data. For regression analysis of an interrupted series, more points after keep adding power [@zhang-2011-simulation-based-power]. A longer record before the change helps under either method.

***The chart column measures a signal read as a verdict.*** Its rates at $r$ = 0 agree with what the chart's own literature gives for short baselines. From a simulation by Neave, Wheeler [-@wheeler-2012-exact-answers-wrong] reports an average risk of a false alarm on a later value of 2% or less when the limits come from at least 10 values and of less than 1.0% from at least 20. Over a window, taking the weeks as independent, that is at most $1 - .98^{8} = .149$ for 8 weeks and less than $1 - .99^{12} = .114$ for 12; Table 2 has 12.5% and 10.1%, and the second program 11.6% and 8.9%. The industrial-statistics literature gives the same direction for limits estimated from few values [@quesenberry-1993-effect-sample-size].

The rows with autocorrelation bear on a disagreement inside that literature. Wheeler [-@wheeler-2017-autocorrelated-data] holds that autocorrelations between −.6 and .6 do not appreciably affect the computations of the chart; Maragah and Woodall [-@maragah-1992-effect-autocorrelation-retrospective] found more false alarms under positive autocorrelation, and Cryer and Ryan [-@cryer-1990-estimation-sigma-x] poor results from the moving range on correlated values. Here a window read as a verdict claims a change in 33.9% to 39.2% of simulated cases at $r$ = .5, against 10.1% to 12.5% at $r$ = 0. A reader of Wheeler's school will answer that a strongly autocorrelated series is a process that is changing, so that "nothing changed" is this note's description and not the chart's. The rates stand under either description as rates of the verdict "the change worked" when no change was made at the start.

None of this speaks against a chart used as its tradition describes: a signal, then a search for its cause, then evidence that the change lasts, on a baseline of 20 to 30 points [@benneyan-2003-statistical-process-control]. It says that the signal alone, from 12 or 26 weeks, is a poor ground for "it worked".

### Scope

Every rate in this note is for one reading, made once, at a number of weeks fixed before the change. A manager who looks each week and stops at the first claim is not in the tables. The simulated change is a permanent step, and the simulated series have no season. The planning sentences apply to the two-line rule only.

### Limits

1. **No operational record of a company was used.** City requests and product sales stand in for the figures a manager reads. A study on plant or service records with dated, documented changes would say what these tables cannot.
2. **No claim about cause.** A reading of "better" says that the weeks after differ from the weeks before.
3. **The public series are not a null.** They can contain real changes and seasons, and the series of one set share a calendar, so the intervals are too narrow. Deseasonalised series, or series certified free of intervention, would be needed for error rates.
4. **Two parameters were tuned.** The limit of .3 and the minimum of one item a week were chosen after their effect was seen. Rates involving the screen (the "read" columns, Table 8) describe the rule as tuned; a set not used here would test them.
5. **Nothing was registered publicly.** The first program preceded its results, and four rows were declared before they were run. Both dates rest on the history of a working repository that is not public, so a reader has the author's word for them.
6. **The search was open-source only,** several sources were read as abstracts (Table 1), and nobody outside the author's practice reviewed the text.
7. **A public set of 430 interrupted series was not used** [@turner-2023-interrupted-time-series]: its file host could not be reached on the three days of the first work. It answered on 30 December 2026, and the set is the natural next one.
8. **One reading at a fixed number of weeks.** A reading repeated each week can only claim more often, and by how much was not measured.
9. **A permanent step, no season, no trend.** Delayed, fading or spread-changing changes, and seasonal series, were not simulated. Outside two rows of Table 7 the simulated series have no trend, so what the rule's trend line costs and what it protects against are not separated.
10. **Chart competitors not run.** The run rule alone, run-chart rules, cumulative-sum and exponentially weighted charts, segmented regression and methods that fit a time-series model were not run, so no reading is ranked above another. The chart is read here as a verdict from its signal alone; the practice its tradition teaches, with a search for the cause and a check that the change lasts, was not simulated.
11. **Unequal false-claim rates.** Table 3 compares readings each at its own rate from Table 2; no comparison at matched rates is made. Operating-characteristic curves over a range of step sizes would allow one.
12. **An interest to declare.** The two-line rule in the form studied is used in the author's advisory practice. The note is not evidence for any other claim of that practice.
13. **The start after the worst month looks both ways.** It is the worst four weeks of the whole stretch, chosen with the weeks after it in view. The counting argument and Tables 4 and 5 are for that selection. A start chosen from the past alone, by the worst month so far or by a month over a threshold, is weaker and was not run.

## Data and Code Availability

The programs, the result tables and the declaration of the added rows are openly available at <https://github.com/spectralbranding/orgschema-lab-papers/tree/main/before-after-readings>, the code under an MIT licence. The fixed weekly extract of the city set and a copy of the result tables are archived as a dataset under CC BY 4.0 at [10.57967/hf/12875](https://doi.org/10.57967/hf/12875). The city data are from NYC Open Data, set `erm2-nwe9` [@nyc-2026-311-service-requests], downloaded on 29 December 2026; the source is updated daily and past records can be corrected, which is why the extract is kept; `reproduce.sh` downloads it from the dataset and compares its checksum. The sales data are from the UCI Machine Learning Repository under CC BY 4.0 [@tan-2014-sales-transactions-weekly] and are downloaded by `reproduce.sh`, which compares the file's checksum, and are not redistributed.

## Acknowledgments

AI assistants (Claude Fable 5.2, Gemini 4 Argon, Grok 4.7) were used for initial literature search, for software development — implementing and running the companion computation scripts that reproduce the paper's reported numerical and simulation results — and for editorial refinement; all theoretical claims, propositions, and interpretations are the author's sole responsibility. The literature search included search-grounded queries to language models, and every source they named was checked against its Crossref or DataCite record before it was cited. A language model was also asked to criticise the first tables, and the rows added on 29 December answer that criticism. This work received no external funding.

## CRediT contributions

Conceptualization, methodology, software, formal analysis, investigation, writing — original draft, writing — review and editing: Dmitry Zharnikov.

## References

::: {#refs}
:::
