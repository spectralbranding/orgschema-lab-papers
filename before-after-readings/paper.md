# Three Readings of One Weekly Figure Before and After a Change: A Note on False Claims

Dmitry Zharnikov

ORCID: 0009-0000-6893-9231

DOI: [10.5281/zenodo.25778376](https://doi.org/10.5281/zenodo.25778376)

Working Paper v1.0.0 – December 2026

## Abstract

A manager who changes a process and compares a weekly figure before and after meets three readings: the sign of two averages, a control chart read as a verdict, and a two-line rule from single-case research. This note sets them side by side on simulated and public series of 12 to 26 weeks before and 8 to 12 after, and names each column's published source. With nothing changed, the two-line rule claims a change in 1.1% to 5.2% of the simulated series it reads when neighbouring weeks correlate at .2 or less, and in 8.0% to 20.7% at .5 or more. Its screen against autocorrelation passes 74.3% of 12-week records with a true correlation of .5. Four weeks after the worst month of a record almost always look better than the four before, by selection alone. Rows declared publicly before they were run add other charts, regression, a weekly repeated reading and a start chosen from the past alone. Set to equal false-claim rates on simulated series of known correlation, a cumulative-sum chart finds smaller steps than the two-line rule in four of six cases. Two declared rows could not be run. No novelty is claimed beyond an open-source search.

**Keywords:** before-and-after comparison, regression to the mean, control chart, dual-criteria method, false positive rate, interrupted time series, autocorrelation, quality improvement

---

A manager changes something in a process, waits, and looks at a weekly figure: orders late, requests closed in time, items sold. Three readings of that figure are within reach. The first compares two averages. The second draws a control chart from the weeks before and looks for a week after that falls outside its limits. The third comes from single-case research, where a treatment is judged on one person's record: two lines are drawn from the weeks before, and the weeks after are counted against them.

Each reading has its own literature. Regression to the mean after an extreme value is described in evaluation research and epidemiology [@campbell-1969-reforms-experiments; @barnett-2005-regression-mean-what]. The false signals of a chart whose limits come from a short record are tabulated in industrial statistics [@quesenberry-1993-effect-sample-size; @jensen-2006-effects-parameter-estimation]. The error rates of the two-line rule are measured in behaviour analysis [@fisher-2003-visual-aids-structured; @lanovaz-2017-using-dual-criteria]. The three are separate literatures, and a manager can meet all three readings in one week.

This note puts the three on the same weekly series, at the lengths a manager has: 12 or 26 weeks before a change and 8 or 12 after. It reports how often each claims a change when nothing changed, and how often each finds a change that was put there. It makes four contributions, and each is modest.

1. **A side-by-side table with the source of each column** (Background; Results, first two subsections). The rates are replications of published results at new lengths. What an open-source search did not find is the three readings in one table.
2. **Four rows the sources do not give at these lengths** (Results): the two-line rule's rates on the series it agrees to read; its rates when the change was started after the worst month, with and without the remedy it carries; the share of autocorrelated series that pass its screen; and the smallest change it finds, by weeks before and weeks waited.
3. **A counting argument for four weeks against four** (Results, third subsection). After the worst month of a record, four weeks against the four before say "better" in 97.5% to 100% of cases. The note shows that this follows from how the start was chosen, on any series, and backs the argument with a count. The start is chosen looking back over the whole record. For a start chosen from the past alone the argument gives no bound, and the rate measured is 53.7% to 96.5% on simulated series.
4. **Rows declared in public before they were run** (Method, last subsection; Results, last five subsections). The first posting of this note listed what it had not run. Eight rows answering that list were declared in a public commit on 30 December 2026, before their programs were written: a reading repeated every week, five other charts and regressions, readings set to equal false-claim rates, changes of other shapes and a yearly wave, a start chosen from the past alone, the worst-month comparison on the windows the rule reads, and two rows on a public set of interrupted series. Six were run and are reported whatever they showed. Two could not be run.

The note does not say which reading a manager should use. One declared row compares the readings at equal false-claim rates, by a criterion fixed beforehand; it does not favour the two-line rule, which is the reading the author uses. Outside that row the readings are each at their own rate and are not ranked. The note claims no novelty beyond the search described below, which covered open sources only. Nobody outside the author's practice reviewed it before posting.

## Background

### The Three Readings

***The sign of two averages.*** The average of the weeks after is compared with the average of the weeks before, or the last four weeks with the next four. Lower is better or higher is better, and the sign of the difference is the verdict.

***A control chart read as a verdict.*** An individuals chart is drawn from the weeks before: a centre line at their average and limits at 2.66 times their mean moving range on either side [@guthrie-2020-nist-sematech-handbook]. A week after that lies beyond a limit on the better side is taken to show that the change worked. A second version also counts eight weeks in a row on one side of the centre line, one of the Western Electric rules as the same handbook lists them; the corresponding test of Nelson [-@nelson-1984-shewhart-control-chart] uses nine. The chart's own tradition teaches the first step of this reading and not the last. Limits are computed from a baseline and carried forward, and a later point outside them, or a run, is taken as a signal that the process has changed; where the signal coincides with a known and deliberate change, the chart is used to characterize its effect [@wheeler-2012-when-should-we; @benneyan-2003-statistical-process-control]. The same texts then ask for the cause to be established and for the change to be seen to last, and they say that 20 to 30 baseline points are needed [@benneyan-2003-statistical-process-control]. The readings studied here stop at the signal and take it as the verdict that the change worked. They are labelled "read as a verdict" in every table.

That tradition also refuses the question this note puts to the chart. Deming held that rules for detecting special causes are not tests of a hypothesis that a system is stable [-@deming-1986-out-of-the, as quoted by Woodall]. Woodall [-@woodall-2000-controversies-contradictions-statistical] sets out the dispute, with Juran and Box on one side and Deming and Wheeler on the other, and places the resemblance to repeated testing in the monitoring of a process whose limits are already fixed. A rate of false claims is therefore a statistician's measure of the reading. It is used here because the reading is offered to a manager as an answer to "did it work", and an answer of that kind has an error rate.

***The two-line rule.*** The average line and the least-squares trend line of the weeks before are extended over the weeks after. A week after counts when it lies beyond both lines by 0.25 standard deviations of the weeks before. A change is claimed when the count reaches the smallest number that tosses of a fair coin reach with probability at most .05: 7 of 8 weeks, 10 of 12. This is the conservative dual-criteria method of Fisher, Kelley and Lomas [-@fisher-2003-visual-aids-structured]. The version studied here adds three things, which the Method section states in full.

### What Is Already Known About Each Column

Table 1 names, for each column of Tables 2 to 8, the published result it repeats. The two closest works are discussed after it.

**Table 1.** Each Column Repeats a Published Result; the Arrangement Was Not Found.

| Reading or condition | Published result | Source | What the source does not cover |
|---|---|---|---|
| Two-line rule, nothing changed | Type I error under 5% at every level of autocorrelation studied, on simulated series | Fisher, Kelley and Lomas [-@fisher-2003-visual-aids-structured] | Phases of 12 to 26 points; a chart; a start chosen after a bad spell |
| Two-line rule, real series | False positives by phase length on 16,927 datasets from published graphs, and on unpublished clinical baselines | Lanovaz, Huxley and Dufour [-@lanovaz-2017-using-dual-criteria]; Falligant et al. [-@falligant-2020-using-dual-criteria] | Phases of more than 6 points; operational or business series |
| Two-line rule, longer phase after | Ten points after against five raised Type I error from 3.0% to 5.9% and left power at 49.8% against 49.2% with a fixed baseline | Lanovaz and Primiani [-@lanovaz-2023-waiting-baseline-stability] | Phases after of 8 to 26 points |
| Chart, limits from a short record | About 300 values are needed before estimated limits perform like known ones | Quesenberry [-@quesenberry-1993-effect-sample-size]; reviewed by Jensen et al. [-@jensen-2006-effects-parameter-estimation] | A window of 8 or 12 weeks read as a verdict |
| Chart, autocorrelated values | Moving-range limits do poorly on correlated values; positive autocorrelation raises false alarms | Cryer and Ryan [-@cryer-1990-estimation-sigma-x]; Maragah and Woodall [-@maragah-1992-effect-autocorrelation-retrospective]; Alwan [-@alwan-1992-effects-autocorrelation-control] | The same |
| Chart, run rules added | With known limits, eight in a row lowers the in-control run length from 370 points to 153 | Champ and Woodall [-@champ-1987-exact-results-shewhart] | Estimated limits |
| Chart rules on short series | Sensitivity and specificity on 10 to 40 points | Anhøj and Wentzel-Larsen [-@anhj-2018-sense-sensibility-diagnostic] | Centre and spread are taken as known |
| Start after an extreme | A reform after an exceptionally bad year is followed by a better one through instability alone | Campbell [-@campbell-1969-reforms-experiments]; Morton and Torgerson [-@morton-2003-effect-regression-mean]; Barnett, van der Pols and Dobson [-@barnett-2005-regression-mean-what] | Rates for a chart or a two-line rule under that selection |
| Start after an extreme, firms | A 5% test rejects in 77.9% to 88.8% of samples from the lowest tenth of past performance; in 4.6% to 4.8% when matched on it | Barber and Lyon [-@barber-1996-detecting-abnormal-operating] | The weekly record of one process |
| Short-record autocorrelation | Biased when the mean is estimated from the series; every method tried underestimates it, most under 24 points | Marriott and Pope [-@marriott-1954-bias-estimation-autocorrelations]; Huitema and McKean [-@huitema-1991-autocorrelation-estimation-inference]; Turner et al. [-@turner-2021-evaluation-statistical-methods] | Its effect on a screen at .3 |
| Placebo starts on real series | Laws never passed show an effect at the 5% level for up to 45% of them | Bertrand, Duflo and Mullainathan [-@bertrand-2004-how-much-should] | Chart-reading rules; one series with no comparison series |

*Notes*: Every source was read in full text for the passage the row relies on, and none from first page to last; for Campbell, pages 409 to 416; for Barber and Lyon, pages 359 to 383 (their Table 8). Twelve of the sources were cited from their abstracts in the first posting; their full texts were read on 30 December 2026 and the wording of the rows was brought to what they say. Fisher, Kelley and Lomas give their rates in a figure with no table behind it, and "under 5%" is read from that figure. Lanovaz, Huxley and Dufour, and Falligant et al., study phases of 3 to 6 points. Quesenberry adds that with estimated limits false alarms after short runs increase; Maragah and Woodall, that negative autocorrelation widens the limits; Champ and Woodall, that four rules together lower the run length to 92; Alwan, that with moving-range limits 63.8% of a chart's signals are not signals in the underlying errors when the values follow a first-order autoregression with parameter .20. Marriott and Pope derive the bias for a fitted mean and say of further fitted constants, such as a trend, that the bias will generally be at least as serious.

***The closest work in method.*** Fisher, Kelley and Lomas [-@fisher-2003-visual-aids-structured] already ran the design used here: simulated series with autocorrelation, a step of known size, Type I error and power, and the two-line rule against other readings. Their other readings were the split-middle method and two statistical methods for time series, and their phases were short: graphs of 10 and 20 points, 5 and 10 to a phase. Their errors follow a first-order moving average, which they call autoregressive: its lag-1 autocorrelation is at most .5 and it has none beyond lag 1. The series below with $r$ = .5 and .8 are therefore more persistent than any in their study. What this note adds to their table is a chart, the sign reading, phases of the length of a quarter or half a year, and a start chosen after a bad spell. Wolfe and Ferron [-@wolfe-2026-type-i-error] review Type I error across the methods of single-case research. Type I error above 5% has been reported for the rule in some conditions, for example 5.9% with ten points after a fixed baseline [@lanovaz-2023-waiting-baseline-stability]; the rates below on series with high autocorrelation are of that kind.

***The closest work in arrangement.*** The software of Auerbach and Zeitlin [-@auerbach-2021-ssd-r] for single-subject data offers tests of phase means, control charts including the individuals chart, and the conservative dual-criteria rule in one package for judging a single series before and after; its manual was read, the book was not. Orme and Cox [-@orme-2001-analyzing-single-subject] had proposed control charts for single-subject data, and Pfadt and Wheeler [-@pfadt-1995-using-statistical-process] had brought control charts into the journal that later published the two-line rule. These works put the readings side by side as tools. No rates for them on the same series were found there.

***Charts against regression.*** In quality improvement the comparison usually drawn is between a control chart and segmented regression of an interrupted series [@fretheim-2015-statistical-process-control; @andersson-hagiwara-2016-interrupted-time-series], each on one worked example. Regression methods have their own simulation and empirical literature [@turner-2021-evaluation-statistical-methods; @turner-2021-comparison-six-statistical; @zhang-2011-simulation-based-power]. Tables 2 to 8 run no regression method; segmented regression under three estimations is among the declared rows (Tables 10 to 14). Improvement teams are also taught run-chart rules, which count runs about the median and have published rates [@perla-2011-run-chart-simple; @anhj-2014-run-charts-revisited]. Anhøj [-@anhj-2015-diagnostic-value-run] compared three sets of such rules on simulated series with a median from 6, 12 or 18 baseline points and as many points after, with and without a shift of two standard deviations, which is the design used here at nearly the same lengths, on independent values. Those rules are among the declared rows too, at the settings of Anhøj and Olesen; the chart readings of Tables 2 to 5 should not be taken for them. Benneyan, Lloyd and Plsek [-@benneyan-2003-statistical-process-control] set out how charts are meant to be used in that field.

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

The rule also answers a question before the change starts: how large a steady change it would find. A planning function draws simulated series with a lag-1 correlation of .2 until 2,000 have passed the screen, and reports the step, in standard deviations of the weeks before, that the rule reads as better in 80% of them. It works the step out on the worse side and relies on the symmetry of normal series; Table 7 then tries the size on skewed ones.

### The Chart Readings and the Sign Reading

The chart's centre line is the average of the weeks before and its limits are 2.66 times their mean moving range away. "Chart, limits" says better when at least one week after lies beyond the limit on the better side, and worse likewise; both can happen in one window. "Chart, limits and run" also counts eight weeks after in a row on one side of the centre line. For twelve independent weeks and known limits the first reading would give a false signal in $1 - (1 - .0027)^{12} = .032$, or 3.2%, of cases, and for eight weeks in 2.1%. The sign reading compares the averages of all weeks after and all weeks before, and separately the four weeks after with the four before.

### Series and Starts

***Simulated series.*** First-order autoregressive, normal, with a lag-1 correlation $r$ of 0, .2, .5 or .8 and unit variance; 2,000 series per case. A real change is a permanent step of 1.5 standard deviations to the better from the start onward. That step is in standard deviations of the simulated process. The rule's margin and the sizes of the planning function (Table 6) are in the sample standard deviation of the weeks before, which runs low on a short autocorrelated record. A second program, written apart from the first with other code and another seed, draws 40,000 series per case for the main rows.

***City requests.*** The share of New York City service requests closed within 7 days, by week and type of request, for the 104 weeks from 2 January 2023 [@nyc-2026-311-service-requests]. Seventy-three types have a request in every week, at least 10 a week on average, and between 5% and 95% closed within 7 days. Their lag-1 correlations have quartiles .34, .46 and .69.

***Product sales.*** Items sold a week over 52 weeks for 811 products [@tan-2014-sales-transactions-weekly]; the 547 that sell at least one item a week on average are read. This is step 7 of the rule applied to whole series; the simulated series do not exercise that step. Their lag-1 correlations have quartiles −.05, .06 and .17.

Both public sets are read both ways round, as if lower were better and as if higher were, and the two are averaged. Neither is known to be free of real changes, and the series of one set share a calendar. Their rates are reported as rates of claims and are not error rates.

***Starts.*** A *random start* treats a randomly drawn week as the start of a change that did not happen, after the laws that were never passed of Bertrand, Duflo and Mullainathan [-@bertrand-2004-how-much-should], who give such laws to random states and years; only the random date carries over to a single series. Each public series gives 10 random starts, drawn with replacement and read both ways, 20 windows. A *start after the worst month* takes a stretch of the series, lists every week that could be a start, and picks the one whose preceding four weeks have the worst total; where two totals are equal the earlier start is taken. The choice uses the whole stretch, the weeks after the chosen start included: it is the choice of someone who looks back over a record and picks its worst month. A manager who acts in the week itself knows only the weeks so far. That weaker selection is one of the declared rows (Tables 15 and 16). Simulated and city stretches allow 52 possible starts; the sales series are 52 weeks long, which leaves 15 at 26 weeks before and 12 after and 29 at 16 and 8. Each public series gives five stretches read both ways, 10 windows; a sales series is its own only stretch, so its 10 windows are two distinct windows counted five times. Under this start the two-line rule is run twice, with the four weeks left out of its lines (step 6) and with them left in, and the chart likewise. Windows are 26 weeks before and 12 after, and 12 and 8; under the start after the worst month the shorter window has 16 weeks before, so that 12 remain when four are left out.

For a simulated case the interval given is the Wilson score interval for a proportion. For a public set each series contributes the average over its windows, and the interval resamples whole series 500 times. Where a rate is over the windows the rule reads, a series with no such window is left out: at 26 + 12 weeks 69 of the 73 city series and 545 of the 547 sales series remain. The public rows of Table 7 are the exception: they are pooled over all readable windows.

### What Was Fixed Before the First Run, and What Was Added After

The readings, the filters on the public sets and one yardstick were written into the first program before its first run on 28 December 2026: a reading is acceptable when, with nothing changed, it claims a change in either direction in at most 10% of cases from a random start, and says better in at most 10% after the worst month. The 10% is a working limit with no external grounding. Nothing was registered publicly, so these rows are not called pre-registered. They are the confirmatory part of the note in the weak sense that the program preceded its results.

Four rows were added on 29 December after the first results had been seen and a critical reading of the first tables, made with a language model, had named what they lacked: the count behind the worst-month comparison; the two-line rule with the four weeks left in; every reading on the windows the rule agrees to read; and the share of series that pass the screen. They were declared in a dated file, committed to the author's working repository before the programs were rerun, with the statement that each would be reported whatever it showed; a copy is published with the code. The fourth could already be read from a column of the first results and the declaration says so. These rows are exploratory. One comparison of the first version was removed: a chart with limits widened until it claimed as seldom as the two-line rule, which is a weak detector of a steady step by construction.

An AI assistant wrote and ran the programs under the author's direction and searched the literature; the Acknowledgments give the detail. After the first posting, on 30 December 2026, a session of the assistant that had not written the note read it against the programs and opened the tabled sources. The changes that followed are named where they occur: a label, several readings of the tables, the wording of Table 1 and the intervals of simulated rows.

Three cells of Table 5 were corrected on 31 December 2026. The start after the worst month compares totals of four weeks, and for one city series two possible starts have totals that are equal in exact arithmetic. Which of the two was taken depended on how the interpreter rounds a running sum, and that differs between the version of Python that made the first files (3.9.6) and versions from 3.12 on. The program now adds the totals exactly and takes the earlier start, and it gives the same files under both versions. The start moved for 5 city windows of 730. For the two-line rule on the city set Table 5 now has 5.1%, 8.5% and 13.3% where the first posting printed 4.4%, 7.8% and 12.6%. No other cell of Tables 2 to 8 changed, and no reading against the 10% yardstick changed. The defect was found because one of the rows declared on 30 December had to equal Table 5 and did not.

### The Rows Declared on 30 December 2026

The first posting listed what it had not run: the public series as a null, the two tuned parameters, a set of interrupted series, a reading repeated each week, other shapes and seasons, other charts and regression, and equal false-claim rates (its Limits 3, 4 and 7 to 11); the independent reading added the look-ahead of the start after the worst month and the rate after the worst month on the windows the rule reads. Eight rows that answer this list were written into a second declaration, each with its design and, where one could be stated, the reading to be made of it. The declaration was committed to the public repository of the code on 30 December 2026 at 20:34 UTC (commit `bc074af`), before any program for its rows was written. It has five rules. Every row is reported whatever it shows. No analysis of the same data is added afterwards. A row that cannot be computed as declared is reported as such and is not redefined. Every departure from the text is listed with its reason. A program found after its run to depart from the text is corrected and run again, and both outputs are kept.

The rows were first run between 00:14 and 00:25 UTC on 31 December 2026. The program of two of them, B7 and B8, was then run twice more, for the reasons given at the end of this subsection; the other rows were run once. The full report is the file `RESULTS_DECLARATION_2026-12-30.md` beside the code, with the departures and the sentences of the declaration that left a computation open. Its 29 tables, D1 to D29, are in `output/tables/declared_tables.md`. Tables 9 to 17 below are a selection, and no figure is given here for these rows that is not in those two files or in the result files they are written from.

***The rows.*** B2 reads the two-line rule after every week from the 8th to the 26th and stops at the first claim. B4 runs five other readings beside the three of Table 2. B3 sets the readings to one false-claim rate and compares the steps they find. B5 adds a step that starts four weeks late, a change that fades, and a yearly wave. B7 chooses the start from the past alone. B8 gives the two-line columns of Table 5 on the windows the rule reads. B1 and B6 were to read a public set of 430 interrupted series [@turner-2023-interrupted-time-series] and to test the rule's two tuned parameters on it. They were not run: the host that serves the set's files did not answer on 30 and 31 December 2026. Nothing of the set was downloaded or opened, and no other set was put in its place.

***The other readings (B4).*** The centre is the average of the weeks before, and sigma is their mean moving range divided by 1.128, the estimate behind the chart's limits. *Run of eight alone*: eight weeks after in a row on one side of the centre, with no limits. *Run-chart rules*: the two rules of Anhøj and Olesen [-@anhj-2014-run-charts-revisited] about the median of the weeks before, counted over the whole window as in Anhøj [-@anhj-2015-diagnostic-value-run]. A signal is a longest run longer than $\log_2 n + 3$, rounded, or fewer crossings of the median than the lower 5th percentile of a binomial count of $n - 1$ trials with probability one half, $n$ being the weeks not on the median. The source gives a signal no direction; here it reads "better" when more of the weeks after lie on the better side of the median. *Cumulative sum*: the tabular chart of the handbook [@guthrie-2020-nist-sematech-handbook], started at the first week after, with $k$ = 0.5 sigma and $h$ = 4 and 5 sigma. *Weighted average*: the handbook's exponentially weighted chart, with weights $\lambda$ of 0.2 and 0.3 and limits at three sigma times $\sqrt{\lambda / (2 - \lambda)}$. *Segmented regression*: the model of Turner et al. [-@turner-2021-evaluation-statistical-methods], fitted to the whole window: a level and a slope before the start, a change of level at the start and a change of slope after it, with errors that follow a first-order autoregression. A change is claimed when the two-sided test of the change of level is significant at .05, on $n - 4$ degrees of freedom. The model is estimated in three ways: ordinary least squares, which ignores autocorrelation; Prais–Winsten; and restricted maximum likelihood.

Two details of the regressions are choices of this note and not of the source. The Prais–Winsten rows estimate the lag-1 correlation as the sum of products of neighbouring residuals over the sum of squares of all residuals. The supplementary file of Turner et al. was read after the run. Its equation 11 divides by the sum of squares of all residuals but the last, which gives an estimate larger in size by about one part in the number of weeks. The rows were not run again with that estimate: a rerun would be an analysis beyond the declared ones. For restricted maximum likelihood, the declaration does not say what failing to converge means for a search between −.99 and .99. Here a search that ends at one of those bounds counts as not converged, and the window then claims nothing. The rate with the end value kept as the estimate is given beside it.

***Equal false-claim rates (B3).*** One setting of each reading is moved until, on 40,000 simulated series with nothing changed, the reading claims a change in 5% of the windows the two-line rule reads: the margin of the two-line rule, the multiple of the moving range for the chart with limits, $h$ for the cumulative sum, the width of the limits for the weighted charts, and the level of the test for the regressions by least squares and by restricted likelihood. The readings are then made on 20,000 other series, with steps of 0 to 3 standard deviations. Fixed beforehand: one reading finds smaller steps than another only where the step it reads as better in 80% of windows is lower by more than 0.25.

***Starts chosen from the past alone (B7).*** Selection (a), the worst month so far: going forward through the possible starts, the first whose preceding four weeks total worse than every earlier run of four weeks of the stretch. Selection (b), a month over a threshold: the first possible start whose preceding four weeks average worse than all earlier weeks of the stretch, by at least one standard deviation of those weeks. A stretch in which no possible start meets the selection gives no window.

***Checks.*** Before the rows were run, the chart readings were run with the centre and sigma known, on independent normal values, 400,000 runs each. The five average run lengths were 370.11, 152.87, 91.89, 335.94 and 929.85. Each is within three standard errors of the published figure: 370.40, 152.73 and 91.75 [@champ-1987-exact-results-shewhart], and 336 and 930 [@guthrie-2020-nist-sematech-handbook]. The weighted chart and the regressions have no published figure of this kind. A second program repeats the simulated rows of B2 and B4 on 40,000 series a case; a separate session of the AI assistant wrote it from the declaration alone. Fixed before the run: two rates disagree when their 95% intervals do not overlap. Of 952 rates given by both programs, two disagree, and about six of 952 independent comparisons would by chance: the chart with limits at one week of B2 (52.7% against 53.9%), and the two-line rule's rate of "better" in one case of B4 (0.54% against 0.38%). The simulated rows of B2, B4, B5 and B7 have 20,000 series a case; B3 is set on 40,000 and read on 20,000 others; B8 uses the 2,000 series of Table 5. Rows B3, B5, B7 and B8 have no second program.

***What a reader has for the order of events.*** The declaration's precedence is public. The programs were committed before the run in the author's working repository, which is not public, so for the order of programs and run a reader has the author's word. One program was corrected after its run under the fifth rule, and the correction of Table 5 described above came out of that. After Table 5 was corrected the program was run once more on the corrected starts. Six lines changed in each of two result files, all on the city set, by 0.7 to 0.8 points, and no reading against the yardstick changed. The rows as first reported are kept beside the present ones, and the results file gives both.

## Results

### Nothing Changed, Start at a Random Week

The sign reading always claims something: two averages differ. On simulated series with $r$ = 0 it says "better" in 50.2% of cases over all weeks [48.1, 52.4] and in 50.7% for four weeks against four [48.5, 52.9].

Table 2 gives the other readings. The two-line rule is shown twice: over all windows, where a refusal to read counts as no claim, and over the windows it agrees to read.

**Table 2.** With Nothing Changed, the Two-Line Rule Claims a Change in Under 5% of These Simulated Series Where Neighbouring Weeks Correlate Weakly, and in More of the Series It Reads Where They Correlate Strongly.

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

On simulated series with $r$ of 0 or .2 the two-line rule claims a change in 0.7% to 4.2% of cases, and in 0.7% to 4.6% of those it reads. The second program gives 0.9%, 2.9%, 2.0% and 4.6% for the same four rows on 40,000 series each. Its figures are the better estimates: the eight simulated cases of the first program start from one seed, and at $r$ = .2 with 26 + 12 weeks its 1.1% [0.7, 1.6] lies below the larger run. Both programs put all four rows under 5% over all windows. On the windows read, the last of the four rows is at about 5% and not under it: the 20,000 series of the declared rows give 1.1%, 2.8%, 2.2% and 5.2% [4.9, 5.5] for the four (Table 10), and their second program 5.2% [5.0, 5.5] for the last. At $r$ = .5 and .8 the rule's rate over all windows stays low because it refuses most of them: on the windows it reads it claims a change in 6.5% to 19.7%, and three of those four rows are over the 10% yardstick. On the city set, whose series are strongly autocorrelated, it claims a change in 16.8% and 16.5% of the windows it reads.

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

*Notes*: ᵃ One week beyond a limit read as a verdict on the change (Background). Percentage of windows read as better after a step of 1.5 standard deviations to the better (public sets: 1.5 times the spread about a straight line through the window). "All" counts a refusal of the two-line rule as not found; "read" keeps only the windows it reads, for every reading. The columns are not at equal false-claim rates (Table 2) and are not a ranking; Table 12 sets the readings to one rate.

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

With the four weeks left out, the two-line rule says "better" in 0.5% to 6.4% of simulated cases and 4.9% to 8.3% of public windows. With them left in, the rate is higher in every row: 1.8% to 9.8% of simulated cases and 8.5% to 14.0% of public windows. Counted over all windows it stays within 10% on every simulated row, the highest being 9.8% [8.5, 11.1], and is above 10% on three of the four public rows, with an interval clear of 10% on one of them.

These rates count a refusal as no claim, and the two versions do not read the same series: with the weeks left in, the lines rest on four more weeks and the screen passes fewer series. At $r$ = .5 the rule reads 35.0% and 59.4% of series with the weeks left in, against 57.3% and 80.4% with them left out; at .8 it reads 10.8% and 40.0%, against 21.1% and 62.3% (column `read` of `added_r1.csv`). As in Table 2, a low rate over all windows at these correlations is partly a count of refusals. The rate on the windows read is one of the declared rows (Table 17).

**Table 5.** After the Worst Month, Leaving the Four Weeks Out Lowers False "Better" for Every Reading; the Two-Line Rule With Them Left In Is Above 10% on Three of Four Public Rows, With an Interval Clear of 10% on One.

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
| City requests | 26 + 12 | 5.1 [2.1, 8.6] | 8.5 [4.8, 13.2] | 13.6 [9.3, 18.4] | 14.9 [10.0, 20.4] | 17.7 [12.7, 23.3] | 23.7 [17.7, 30.3] |
| City requests | 16 + 8 | 4.9 [2.5, 7.8] | 13.3 [9.0, 18.6] | 17.4 [11.9, 21.9] | 23.4 [17.9, 28.9] | 20.1 [14.9, 24.8] | 28.9 [22.9, 35.3] |
| Product sales | 26 + 12 | 8.3 [6.8, 10.0] | 11.5 [9.8, 13.2] | 7.4 [5.9, 9.0] | 8.2 [6.7, 9.9] | 18.0 [16.1, 20.2] | 21.0 [18.8, 23.0] |
| Product sales | 16 + 8 | 6.1 [4.7, 7.7] | 14.0 [12.0, 15.9] | 9.4 [7.9, 11.2] | 10.1 [8.3, 11.9] | 14.0 [12.0, 15.8] | 17.5 [15.3, 19.7] |

*Notes*: ᵃ One week beyond a limit read as a verdict on the change (Background). Percentage of windows read as better with nothing changed, start after the worst four weeks. "Left out": the four weeks before the start are not used for the lines or the limits. Rates count a refusal of the two-line rule as no claim, and its two versions read different shares of series (text). Public sets: 10 windows per series, [95% interval, whole series resampled]; not error rates. Three cells of the first two city columns were corrected on 31 December 2026 (Method).

### How Large a Change, and How Long to Wait

Before a change starts, the weeks before are enough to say how large a steady change the rule could show. Table 6 gives the smallest step it reads as better in 80% of simulated series. With 26 weeks before, the size falls from 1.90 at 8 weeks after to 1.57 at 18 and is 1.55 at 26. With 12 weeks before it is lowest at 13 weeks after and higher at 26 than at 8. With 52 weeks before it falls at each of the waits shown, from 1.73 to 1.22.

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

*Notes*: Percentage of readable windows in which a step of the planned size is read as better; the plan aims at 80. Simulated rows: 2,000 series each before the screen. Skewed: log-normal. Drift: a steady trend of 0.03 standard deviations a week across the whole window. The two public rows are pooled over all readable windows and are not averaged within a series.

The last row added is the share of simulated series that pass the rule's screen (Table 8). At a true correlation of .5 the screen passes 43.0% of series when the record has 26 weeks and 74.3% when it has 12; at .8 it passes 11.7% and 56.6%.

**Table 8.** The Screen at .3 Passes Three Quarters of Series With a True Correlation of .5 When the Record Has 12 Weeks.

| True correlation of neighbouring weeks | 26 weeks before | 12 weeks before |
|---|---|---|
| 0 | 97.3 | 96.7 |
| .2 | 87.0 | 90.2 |
| .5 | 43.0 | 74.3 |
| .8 | 11.7 | 56.6 |

*Notes*: Percentage of 2,000 simulated series whose weeks before have an estimated lag-1 correlation of at most .3, so that the two-line rule reads them.

### A Reading Repeated Every Week

Tables 2 to 8 are for one reading at a week fixed beforehand. Table 9 is for a manager who reads the two-line rule after every week from the 8th and stops at the first claim. It gives the share of series with a claim by a given week, beside a single reading made at that week on the same series. The share by a given week cannot be below a single reading it contains. By how much it is higher was not known before the row was run.

**Table 9.** Read Every Week From the Eighth, the Two-Line Rule Is Within 10% by Week 12 Where Neighbouring Weeks Correlate Weakly, and in Three of Four Such Cases by Week 26.

| Series | Weeks | By week 8 | By week 12 | By week 18 | By week 26 | Single, week 8 | Single, week 12 | Single, week 18 | Single, week 26 |
|---|---|---|---|---|---|---|---|---|---|
| Simulated, $r$ = 0 | 26 + 26 | 2.1 | 2.9 | 4.7 | 5.5 | 2.1 | 1.1 | 2.4 | 1.8 |
| Simulated, $r$ = 0 | 12 + 26 | 2.7 | 3.8 | 6.5 | 8.0 | 2.7 | 1.6 | 4.0 | 3.8 |
| Simulated, $r$ = .2 | 26 + 26 | 3.8 | 5.2 | 8.2 | 9.7 | 3.8 | 2.3 | 4.5 | 3.9 |
| Simulated, $r$ = .2 | 12 + 26 | 4.9 | 6.8 | 11.3 | 13.5 | 4.9 | 3.8 | 7.4 | 7.2 |
| Simulated, $r$ = .5 | 26 + 26 | 10.0 | 13.2 | 19.6 | 22.8 | 10.0 | 7.1 | 11.4 | 10.4 |
| Simulated, $r$ = .5 | 12 + 26 | 11.6 | 15.1 | 21.9 | 25.6 | 11.6 | 9.4 | 15.1 | 15.0 |
| Simulated, $r$ = .8 | 26 + 26 | 22.3 | 27.4 | 37.2 | 42.6 | 22.3 | 20.5 | 26.7 | 26.2 |
| Simulated, $r$ = .8 | 12 + 26 | 20.6 | 25.4 | 35.2 | 40.4 | 20.6 | 19.3 | 26.1 | 26.2 |
| City requests | 26 + 26 | 15.2 | 19.7 | 27.5 | 33.1 | 15.2 | 16.0 | 21.0 | 23.3 |
| City requests | 12 + 26 | 12.1 | 15.9 | 24.4 | 28.8 | 12.1 | 13.0 | 20.0 | 22.0 |
| Product sales | 26 + 26 | 27.7 | 33.8 | 43.2 | 46.2 | 27.7 | 25.8 | 35.1 | 26.7 |
| Product sales | 12 + 26 | 8.8 | 12.9 | 23.0 | 28.6 | 8.8 | 9.7 | 19.3 | 21.4 |

*Notes*: Declared row B2. Percentage of series with a claim in either direction, nothing changed, on the windows the two-line rule reads; weeks are before + the 26 weeks after that are read one by one. Simulated: 20,000 series a case, of which the rule reads 2,278 to 19,636; the two cells printed as 10.0 are 10.04 and are outside the yardstick. The sales series have 52 weeks, so 26 + 26 leaves one possible start a series: its 20 windows are two distinct windows counted ten times, and the start is the same calendar week for every product, so that row is for one date and is not comparable with Table 2. Intervals, the rates over all windows and the two chart readings at the same weeks are in Tables D3 to D5 of the results. The public rows are not error rates.

The reading stated beforehand was whether, at $r$ of 0 and .2, the share with a claim is within the yardstick by week 12 and by week 26. By week 12 it is within in all four cases, at 2.9% to 6.8%. By week 26 it is within in three, at 5.5%, 8.0% and 9.7% [9.3, 10.2], and outside in one: 13.5% [13.0, 14.0] at $r$ = .2 with 12 weeks before. A single reading at week 26 gives 1.8% to 7.2% for the same four cases. At $r$ = .5 and .8 the repeated reading is outside the yardstick at every week (10.0% to 42.6%), and on the public sets it is outside from week 12 on (12.9% to 46.2%).

### Other Charts, and Regression

Tables 10 and 11 set five other readings beside the three of Table 2, all on one set of series, with nothing changed. The readings are each at their own setting and are not at equal rates. The reading stated beforehand is, for every line, within the yardstick or outside it, and nothing more.

**Table 10.** With Nothing Changed, on the Simulated Windows the Two-Line Rule Reads, Four Readings Are Within 10% at a Correlation of .2, and One Line of 52 at .5 and .8.

| Reading | $r$ = 0, 26 + 12 | $r$ = 0, 12 + 8 | $r$ = .2, 26 + 12ᵃ | $r$ = .2, 12 + 8 | $r$ = .5, 26 + 12 | $r$ = .5, 12 + 8 | $r$ = .8, 26 + 12 | $r$ = .8, 12 + 8 |
|---|---|---|---|---|---|---|---|---|
| Two-line rule | 1.1 | 2.8 | 2.2 | 5.2 | 8.0 | 11.8 | 18.6 | 20.7 |
| Chart, limits | 8.3 | 10.6 | 14.2 | 15.5 | 33.6 | 31.8 | 70.6 | 59.6 |
| Chart, limits and run | 11.7 | 12.4 | 20.1 | 19.1 | 44.2 | 38.2 | 78.0 | 65.7 |
| Run of eight alone | 3.7 | 2.2 | 7.4 | 4.7 | 21.0 | 13.5 | 48.6 | 32.4 |
| Run-chart rules | 6.0 | 5.9 | 16.3 | 11.3 | 42.9 | 28.9 | 75.7 | 57.1 |
| Cusum, $h$ = 4 | 12.3 | 12.8 | 28.1 | 24.5 | 62.0 | 51.2 | 88.6 | 77.8 |
| Cusum, $h$ = 5 | 6.1 | 7.2 | 17.1 | 15.9 | 50.2 | 40.4 | 83.6 | 70.7 |
| Weighted, $\lambda$ = 0.2 | 6.0 | 7.5 | 16.5 | 16.0 | 48.1 | 40.0 | 82.6 | 70.2 |
| Weighted, $\lambda$ = 0.3 | 7.2 | 9.3 | 18.7 | 18.6 | 51.5 | 43.2 | 84.5 | 73.0 |
| Least squares | 5.0 | 5.0 | 9.6 | 9.0 | 24.4 | 19.6 | 44.3 | 31.4 |
| Prais–Winsten | 8.2 | 11.1 | 10.0 | 13.8 | 17.9 | 20.9 | 30.9 | 28.5 |
| Restricted likelihood | 6.3 | 7.9 | 7.1 | 9.1 | 12.3 | 11.5 | 19.4 | 12.8 |
| The same, end kept | 6.3 | 8.1 | 7.1 | 9.5 | 12.4 | 12.0 | 19.4 | 13.4 |

*Notes*: ᵃ The Prais–Winsten cell printed as 10.0 is 10.01 in the result file and is outside the yardstick. Declared row B4. Percentage of windows in which a change is claimed in either direction; columns give the correlation and the weeks before + after. 20,000 simulated series a case, of which the two-line rule reads between 2,236 ($r$ = .8, 26 + 12) and 19,581 ($r$ = 0, 26 + 12). The first three readings are those of Table 2 on these series. Cusum: the cumulative-sum chart. Weighted: the exponentially weighted chart. The last four lines are the segmented regression under its three estimations; "the same, end kept" is restricted likelihood with a search that ends at a bound kept as the estimate (Method). A 95% interval reaches at most 2.1 points either side at $r$ = .8 with 26 + 12 weeks and at most 1.1 elsewhere; the intervals and the rates over all windows are in Tables D6 to D9 of the results.

**Table 11.** On the City Set Every Reading Is Outside 10%; on Product Sales the Two-Line Rule Is Within at Both Lengths.

| Reading | City requests, 26 + 12 | City requests, 12 + 8 | Product sales, 26 + 12 | Product sales, 12 + 8 |
|---|---|---|---|---|
| Two-line rule | 16.8 [12.0, 21.8] | 16.5 [13.5, 20.3] | 7.3 [5.8, 9.0] | 7.0 [6.0, 8.0] |
| Chart, limits | 46.1 [38.6, 54.8] | 39.0 [33.9, 44.4] | 10.2 [8.2, 12.0] | 17.6 [15.9, 19.3] |
| Chart, limits and run | 62.8 [55.2, 70.5] | 47.4 [42.2, 52.8] | 25.1 [22.6, 27.3] | 23.4 [21.6, 25.1] |
| Run of eight alone | 40.0 [32.7, 46.6] | 21.1 [16.7, 25.5] | 16.7 [14.8, 18.8] | 7.5 [6.5, 8.5] |
| Run-chart rules | 54.6 [48.2, 61.1] | 37.2 [31.8, 42.6] | 27.5 [24.6, 30.5] | 14.2 [12.7, 15.8] |
| Cusum, $h$ = 4 | 66.6 [60.1, 72.8] | 54.5 [49.3, 59.5] | 31.4 [28.7, 34.4] | 26.1 [24.2, 28.2] |
| Cusum, $h$ = 5 | 58.0 [50.9, 65.3] | 45.5 [39.8, 51.3] | 22.0 [19.7, 24.7] | 17.9 [16.3, 19.6] |
| Weighted, $\lambda$ = 0.2 | 57.8 [50.9, 64.9] | 46.6 [41.2, 52.4] | 20.1 [17.6, 22.5] | 18.4 [16.6, 19.9] |
| Weighted, $\lambda$ = 0.3 | 59.6 [52.3, 66.4] | 48.7 [43.1, 54.6] | 20.1 [17.9, 22.4] | 20.5 [18.7, 22.4] |
| Least squares | 23.5 [17.4, 29.5] | 15.4 [12.1, 18.5] | 12.3 [10.5, 14.1] | 7.1 [6.3, 8.0] |
| Prais–Winsten | 20.1 [15.4, 25.4] | 19.2 [15.9, 22.7] | 13.7 [12.1, 15.4] | 12.8 [11.8, 13.9] |
| Restricted likelihood | 12.4 [9.4, 15.7] | 10.3 [8.1, 12.9] | 10.4 [9.1, 11.8] | 9.4 [8.4, 10.3] |
| The same, end kept | 12.8 [9.7, 16.6] | 10.7 [8.0, 13.0] | 10.4 [9.0, 11.7] | 9.8 [8.9, 10.7] |

*Notes*: Declared row B4. Percentage of the windows the two-line rule reads in which a change is claimed in either direction, nothing changed, on the windows and starts of Table 2; [95% interval, whole series resampled]. Readings as in Table 10. The public rows are not error rates.

At $r$ = 0 most readings are within the yardstick. Outside it are the chart with limits and run (11.7%, 12.4%), the cumulative sum with $h$ = 4 (12.3%, 12.8%) and, with 12 + 8 weeks, the chart with limits (10.6%) and Prais–Winsten (11.1%). At $r$ = .2 four readings are within: the two-line rule (2.2%, 5.2%), the run of eight alone (7.4%, 4.7%), least squares (9.6%, 9.0%) and restricted likelihood (7.1%, 9.1%). Both cumulative sums (15.9% to 28.1%), both weighted charts (16.0% to 18.7%), the run-chart rules (16.3%, 11.3%), Prais–Winsten (10.01%, 13.8%) and every chart with limits are outside. At $r$ = .5 and .8 one line of 52 is within, the two-line rule at $r$ = .5 with 26 + 12 weeks (8.0%); the others claim a change in 11.5% to 88.6% of windows. Of the 312 lines of the row, counted over both kinds of window and all twelve cases, 88 are within the yardstick.

On the city set every reading is outside (10.3% to 66.6%). On product sales the two-line rule is within (7.3%, 7.0%), and with 12 + 8 weeks so are the run of eight alone (7.5%), least squares (7.1%) and restricted likelihood (9.4%).

Counted over all windows, restricted likelihood is within the yardstick on all eight simulated rows (6.3% to 9.6%). That rate counts a window that did not converge as no claim, and in three of the four rows at $r$ = .5 and .8 those are 10.9% to 28.7% of windows; with the end value kept the rate is 6.3% to 10.5%, and two of the eight rows are then outside. With a step of 1.5 standard deviations added, each reading is at its own false-claim rate and the rows rank nothing; they are in Tables D10 to D13 of the results.

### Readings at Equal False-Claim Rates

Table 3 compares the readings each at its own rate. For Table 12 one setting of each reading was moved until it claimed a change in 5% of the windows the two-line rule reads, on 40,000 series with nothing changed, and the readings were then made on 20,000 other series (Method). The matching carried over: on the second set the rate with no step is between 4.7% and 5.7% for every reading and case. The margin of the two-line rule moves from 0.25 to between −0.03 and 0.65.

**Table 12.** Set to Claim a Change in 5% of Cases With Nothing Changed, the Cumulative Sum Finds Smaller Steps Than the Two-Line Rule in Four of Six Cases.

| Reading | $r$ = 0, 26 + 12 | $r$ = 0, 12 + 8 | $r$ = .2, 26 + 12 | $r$ = .2, 12 + 8 | $r$ = .5, 26 + 12 | $r$ = .5, 12 + 8 |
|---|---|---|---|---|---|---|
| Two-line rule | 1.42 | 1.93 | 1.60 | 2.16 | 2.04 | 2.63 |
| Chart, limits | 2.35 | over 3 | 2.36 | over 3 | 2.49 | over 3 |
| Cusum | 1.20 | 1.65 | 1.36 | 1.85 | 1.73 | 2.26 |
| Weighted, $\lambda$ = 0.2 | 1.24 | 1.70 | 1.44 | 1.94 | 1.87 | 2.40 |
| Weighted, $\lambda$ = 0.3 | 1.35 | 1.84 | 1.56 | 2.08 | 1.98 | 2.52 |
| Least squares | 1.97 | 2.67 | 2.25 | 2.97 | 2.79 | over 3 |
| Restricted likelihood | 2.08 | over 3 | 2.36 | over 3 | 2.67 | over 3 |

*Notes*: Declared row B3. The smallest step, in standard deviations of the simulated process, that a reading reads as better in 80% of the windows the two-line rule reads, by a straight line between neighbouring steps of 0.25; columns give the correlation and the weeks before + after. "Over 3": not reached at a step of 3. Readings as in Table 10, each with one setting moved (Method). Table 6 is in standard deviations of the weeks before and this table in those of the simulated process, so the two are not comparable. The settings found and the three readings that have whole-number settings and were not matched are in Tables D15 and D16 of the results; the curves are in `declared_b3.csv`.

The criterion was fixed beforehand: one reading finds smaller steps than another only where its 80% step is lower by more than 0.25. By it:

- In all six cases the two-line rule, the cumulative sum and both weighted charts find smaller steps than the chart with limits, least squares and restricted likelihood.
- The cumulative sum finds smaller steps than the two-line rule in four of the six cases: both cases with 12 + 8 weeks at $r$ of 0 and .2, and both cases at $r$ = .5. In the other two the difference is 0.22 and 0.24, and they are not separated.
- In no case does the two-line rule find smaller steps than the cumulative sum or a weighted chart. The weighted charts and the two-line rule are not separated in any case.
- With 12 + 8 weeks the chart with limits and restricted likelihood do not find a step of 3 standard deviations in 80% of windows at any of the three correlations.

A caution was written with the row: the settings are found on series whose correlation is known, and a manager does not know it. The two-line rule is the reading used in the author's practice (Limit 12), and this row does not favour it.

### Changes of Other Shapes, and a Season

***A late step and a fading change.*** Table 13 adds three shapes to the same series, each to the better and at most 1.5 standard deviations: a step from the first week after; a late step, with nothing in the first four weeks and the full step from the fifth; and a fading change, 1.5 in the first week and halved every four weeks.

**Table 13.** A Step That Starts Four Weeks Late Is Read as Better by the Two-Line Rule in 10% to 23% of Cases and by Regression in 1% to 6%, Each at Its Own False-Claim Rate.

| Reading | Nothing changed, either direction | Step, read as better | Late step, read as better | Fading change, read as better |
|---|---|---|---|---|
| Two-line rule | 1.0 to 5.1 | 55.6 to 70.6 | 10.3 to 23.0 | 11.8 to 22.9 |
| Chart, limits | 8.4 to 16.0 | 47.0 to 67.1 | 33.5 to 56.0 | 25.7 to 35.3 |
| Chart, limits and run | 11.7 to 19.8 | 74.2 to 88.5 | 37.1 to 79.8 | 39.7 to 47.7 |
| Run of eight alone | 2.2 to 8.0 | 55.9 to 73.3 | 6.7 to 63.1 | 18.3 to 24.4 |
| Run-chart rules | 5.8 to 15.7 | 60.2 to 76.1 | 10.2 to 48.9 | 23.3 to 33.1 |
| Cusum, $h$ = 4 | 12.0 to 27.3 | 86.0 to 97.6 | 56.9 to 92.2 | 52.6 to 67.2 |
| Cusum, $h$ = 5 | 5.9 to 16.7 | 78.1 to 95.8 | 43.6 to 87.2 | 40.8 to 55.6 |
| Weighted, $\lambda$ = 0.2 | 5.8 to 16.1 | 77.3 to 95.2 | 42.8 to 84.7 | 40.1 to 53.7 |
| Weighted, $\lambda$ = 0.3 | 7.1 to 18.8 | 76.0 to 94.1 | 47.4 to 84.8 | 41.4 to 54.4 |
| Least squares | 4.9 to 9.9 | 35.4 to 59.0 | 1.1 to 5.5 | 31.6 to 48.9 |
| Prais–Winsten | 8.3 to 13.6 | 44.6 to 64.0 | 2.5 to 5.4 | 41.0 to 52.4 |
| Restricted likelihood | 6.3 to 9.2 | 35.1 to 57.9 | 2.0 to 4.0 | 32.4 to 47.0 |
| The same, end kept | 6.3 to 9.6 | 35.7 to 57.9 | 2.1 to 4.0 | 33.1 to 47.0 |

*Notes*: Declared row B5a. Lowest and highest of four simulated cases ($r$ of 0 and .2; 26 + 12 and 12 + 8 weeks), 20,000 series a case, on the windows the two-line rule reads. First column: percentage of windows with a claim in either direction. Other columns: percentage read as better, each reading at its own false-claim rate. Readings as in Table 10. For the fading change a reading of "better" says that there was a change and not that it is still there. The four cases are given one by one in Tables D17 to D20 of the results.

The fall of the two-line rule for the late step was expected beforehand: with four weeks of delay it has at most 4 changed weeks of 8, or 8 of 12, and needs 7 or 10. What the other readings lose was not known. The cumulative sums read the late step as better in 43.6% to 92.2% of cases and the weighted charts in 42.8% to 84.8%, each at its own false-claim rate. The regressions, which test the change of level at the start, read it as better in 1.1% to 5.5%.

***A yearly wave.*** For Table 14 a sine wave of 52 weeks is added to the simulated series, with a height of 0.5 or 1.0 standard deviations of the series without it, and nothing is changed.

**Table 14.** With a Yearly Wave of Height 1.0 and Nothing Changed, the Two-Line Rule Is Outside 10% in Three of Four Cases.

| Reading | $r$ = 0, 0.5, 26 + 12 | $r$ = 0, 0.5, 12 + 8 | $r$ = 0, 1.0, 26 + 12 | $r$ = 0, 1.0, 12 + 8 | $r$ = .2, 0.5, 26 + 12 | $r$ = .2, 0.5, 12 + 8 | $r$ = .2, 1.0, 26 + 12 | $r$ = .2, 1.0, 12 + 8 |
|---|---|---|---|---|---|---|---|---|
| Two-line rule | 4.6 | 4.8 | 15.0 | 9.0 | 6.9 | 7.2 | 16.3 | 11.2 |
| Chart, limits | 14.2 | 13.3 | 32.6 | 21.8 | 22.1 | 19.3 | 41.4 | 28.2 |
| Chart, limits and run | 25.3 | 17.5 | 55.6 | 31.8 | 34.9 | 24.6 | 60.4 | 38.0 |
| Run of eight alone | 13.8 | 5.3 | 40.8 | 15.3 | 19.4 | 8.1 | 43.4 | 18.0 |
| Run-chart rules | 19.4 | 10.2 | 55.0 | 23.5 | 31.4 | 16.2 | 63.5 | 28.9 |
| Cusum, $h$ = 4 | 34.4 | 20.8 | 70.0 | 40.3 | 49.1 | 32.2 | 75.8 | 49.5 |
| Cusum, $h$ = 5 | 24.3 | 13.5 | 61.6 | 30.9 | 37.4 | 22.9 | 67.9 | 39.5 |
| Weighted, $\lambda$ = 0.2 | 23.8 | 13.8 | 60.3 | 32.0 | 36.6 | 23.1 | 67.1 | 40.2 |
| Weighted, $\lambda$ = 0.3 | 23.9 | 15.4 | 59.3 | 33.1 | 37.7 | 25.4 | 67.1 | 41.9 |
| Least squares | 6.8 | 5.1 | 11.9 | 5.2 | 11.7 | 8.9 | 16.7 | 9.3 |
| Prais–Winsten | 10.4 | 11.3 | 15.6 | 11.4 | 11.7 | 13.8 | 16.2 | 14.3 |
| Restricted likelihood | 8.1 | 8.2 | 12.1 | 8.3 | 8.6 | 9.1 | 11.9 | 9.7 |
| The same, end kept | 8.1 | 8.4 | 12.1 | 8.5 | 8.6 | 9.4 | 11.9 | 10.0 |
| Windows read | 97.5 | 97.0 | 95.6 | 96.5 | 86.4 | 91.8 | 82.3 | 91.7 |

*Notes*: Declared row B5b. Percentage of the windows the two-line rule reads in which a change is claimed in either direction; columns give the correlation, the height of the wave from zero to peak, and the weeks before + after. 20,000 simulated series a case; the point of the year at which a series begins is drawn at random. Readings as in Table 10. Last line: percentage of series the two-line rule reads. The rates with a step added are in Tables D21 to D25 of the results.

At a height of 0.5 the two-line rule is within the yardstick in all four cases (4.6% to 7.2%). At 1.0 it is outside in three (15.0%, 16.3%, 11.2%) and within at $r$ = 0 with 12 + 8 weeks (9.0%). Restricted likelihood is within in six of the eight cases and least squares in five; Prais–Winsten is outside in all eight. Of the chart readings only the run of eight alone, with 12 + 8 weeks and a height of 0.5, is within.

One expectation stated beforehand failed in part. A yearly wave is a slow bend across a window of 20 or 38 weeks, so the screen was expected to refuse more series than without a wave. At a height of 1.0 and $r$ = 0 it refuses 4.4% and 3.5% of series. At 0.5 it refuses 2.5% and 3.0%, which is below the 2.7% and 3.3% of Table 8 that the expectation named. Against the same program without a wave, which refuses 1.9% and 2.9%, it refuses more with 26 + 12 weeks and about as many with 12 + 8.

### A Start Chosen From the Past Alone

Tables 4 and 5 are for the worst month of a whole record. Table 15 gives four weeks against four when the start is chosen from the past alone, by one of two selections: (a) the worst month so far, and (b) a month over a threshold (Method). Two expectations were stated beforehand so that they could fail. Campbell's argument predicts a rate of "better" above 50% under both selections at every correlation. The counting argument gives no bound, so the rate was expected to be below that of the worst month of the record on the same stretches.

**Table 15.** With a Start Chosen From the Past Alone, Four Weeks Against Four Say Better in More Than Half of Cases, and in Fewer Than After the Worst Month of a Record.

| Series | Weeks | No start, (a) | No start, (b) | Better, (a) | Better, (b) | Better, worst of the record |
|---|---|---|---|---|---|---|
| Simulated, $r$ = 0 | 26 + 12 | 30.2 | 36.5 | 93.4 | 96.5 | 99.8 |
| Simulated, $r$ = 0 | 16 + 8 | 18.9 | 33.2 | 88.9 | 95.4 | 99.9 |
| Simulated, $r$ = .2 | 26 + 12 | 29.9 | 22.9 | 90.7 | 92.7 | 99.8 |
| Simulated, $r$ = .2 | 16 + 8 | 19.3 | 19.9 | 85.6 | 90.8 | 99.7 |
| Simulated, $r$ = .5 | 26 + 12 | 30.8 | 11.8 | 82.7 | 81.5 | 99.5 |
| Simulated, $r$ = .5 | 16 + 8 | 19.3 | 9.6 | 75.5 | 78.0 | 99.5 |
| Simulated, $r$ = .8 | 26 + 12 | 30.8 | 11.0 | 59.1 | 57.1 | 98.4 |
| Simulated, $r$ = .8 | 16 + 8 | 20.4 | 9.0 | 53.7 | 54.1 | 98.3 |
| City requests | 26 + 12 | 27.3 | 22.9 | 66.4 | 67.3 | 98.4 |
| City requests | 16 + 8 | 17.4 | 18.6 | 62.9 | 60.3 | 97.5 |
| Product sales | 26 + 12 | 50.5 | 54.1 | 67.5 | 75.8 | 97.9 |
| Product sales | 16 + 8 | 26.4 | 38.3 | 70.0 | 75.7 | 98.9 |

*Notes*: Declared row B7. Percentages, nothing changed. (a) The worst month so far; (b) a month over a threshold. "No start": stretches in which no possible start meets the selection. "Better": four weeks after against the four before, on the stretches that have a start. Last column: the selection of Tables 4 and 5 on the same stretches; for the public sets it equals the last column of Table 4. Simulated: 20,000 series a case. Public sets: five stretches a series, each read both ways, averaged within a series over its stretches that have a start; a series with none is left out (84 and 117 of the 547 sales series at 26 + 12 weeks, 17 and 58 at 16 + 8, one city series). The last column is over all stretches and all series. Intervals are in Table D26 of the results.

Both expectations were met in every case. On simulated series four weeks against four say "better" in 53.7% to 93.4% of cases under selection (a) and in 54.1% to 96.5% under (b), less often the more neighbouring weeks correlate, and in every case less often than after the worst month of the record (98.3% to 99.9%). On the public sets the rate is 60.3% to 75.8%, against 97.5% to 98.9%. A stretch has no start in 18.9% to 30.8% of simulated cases under (a) and in 9.0% to 36.5% under (b); on the public sets in 17.4% to 54.1%.

**Table 16.** Under Both Starts From the Past Alone the Two-Line Rule Says Better in at Most 8.4% of the Windows It Reads, and With the Four Weeks Left Out It Says Worse More Often.

| Series | Weeks | (a) left out, better | (a) left out, worse | (a) left in, better | (a) left in, worse | (b) left out, better | (b) left out, worse | (b) left in, better | (b) left in, worse |
|---|---|---|---|---|---|---|---|---|---|
| Simulated, $r$ = 0 | 26 + 12 | 0.1 | 1.3 | 0.7 | 0.1 | 0.1 | 1.4 | 1.0 | 0.1 |
| Simulated, $r$ = 0 | 16 + 8 | 0.4 | 3.5 | 2.2 | 0.2 | 0.3 | 3.7 | 2.3 | 0.0 |
| Simulated, $r$ = .2 | 26 + 12 | 0.4 | 3.2 | 1.6 | 0.3 | 0.3 | 3.5 | 1.4 | 0.2 |
| Simulated, $r$ = .2 | 16 + 8 | 0.7 | 6.7 | 3.5 | 0.5 | 0.7 | 6.9 | 3.7 | 0.2 |
| Simulated, $r$ = .5 | 26 + 12 | 1.0 | 11.1 | 3.8 | 1.5 | 1.1 | 11.4 | 3.5 | 1.6 |
| Simulated, $r$ = .5 | 16 + 8 | 1.3 | 17.1 | 5.2 | 1.9 | 1.0 | 17.8 | 5.0 | 1.2 |
| Simulated, $r$ = .8 | 26 + 12 | 2.1 | 29.2 | 5.6 | 6.8 | 2.0 | 31.6 | 5.6 | 8.0 |
| Simulated, $r$ = .8 | 16 + 8 | 2.2 | 34.8 | 6.1 | 7.6 | 2.2 | 37.0 | 6.2 | 6.2 |
| City requests | 26 + 12 | 1.6 | 33.4 | 6.1 | 16.9 | 1.1 | 32.7 | 2.6 | 12.1 |
| City requests | 16 + 8 | 0.8 | 31.8 | 3.4 | 8.8 | 1.0 | 34.3 | 2.7 | 8.7 |
| Product sales | 26 + 12 | 2.5 | 28.0 | 6.1 | 6.1 | 3.4 | 26.5 | 8.4 | 4.8 |
| Product sales | 16 + 8 | 0.9 | 20.4 | 3.4 | 2.8 | 1.3 | 23.5 | 3.3 | 1.7 |

*Notes*: Declared row B7. Percentage of the windows the two-line rule reads, nothing changed, each version of the rule on the windows it reads: 1,492 to 15,914 simulated series a cell; public sets averaged within a series, a series with no such window left out. (a) The worst month so far; (b) a month over a threshold. "Left out": the four weeks before the start are not used for the lines. The shares read, the rates over all windows, the intervals and the chart readings are in Tables D26 and D27 of the results.

The reading stated beforehand: under both selections the two-line rule is within the yardstick in every row, with the four weeks left out and with them left in. On the windows it reads it says "better" in at most 6.2% of simulated cases and 8.4% of public ones. With the weeks left out it says "worse" more often than "better" in every row: in 1.3% to 37.0% of simulated cases, more often the more neighbouring weeks correlate, and in 20.4% to 34.3% on the public sets. The yardstick for this start counts a false "better" only. Counted over all windows that have a start, the chart readings are within it on simulated series at $r$ = 0 (4.4% to 7.8%), outside at $r$ = .8 (10.8% to 24.9%) and mixed between. On the sales set all are within; on the city set the chart with limits and run is outside with the weeks left in (10.0% to 11.4%) and, in one line of four, with them left out (10.2%).

Table 17 returns to the worst month of a record and gives the two-line columns of Table 5 on the windows the rule reads.

**Table 17.** After the Worst Month of a Record and on the Windows It Reads, the Two-Line Rule With the Four Weeks Left In Is Above 10% in Seven of Twelve Rows.

| Series | Weeks | Left out, windows it reads | Left in, windows it reads | Left out, windows both read | Left in, windows both read | Read, left out | Read, left in | Read by both |
|---|---|---|---|---|---|---|---|---|
| Simulated, $r$ = 0 | 26 + 12 | 0.6 | 1.8 | 0.6 | 1.8 | 98.2 | 96.4 | 95.8 |
| Simulated, $r$ = 0 | 16 + 8 | 1.0 | 4.6 | 1.0 | 4.5 | 98.1 | 95.1 | 94.2 |
| Simulated, $r$ = .2 | 26 + 12 | 0.8 | 3.9 | 0.9 | 3.8 | 90.8 | 81.5 | 79.8 |
| Simulated, $r$ = .2 | 16 + 8 | 1.5 | 8.3 | 1.6 | 8.4 | 93.0 | 85.7 | 83.0 |
| Simulated, $r$ = .5 | 26 + 12 | 3.3 | 9.1 | 5.2 | 9.3 | 57.3 | 35.0 | 33.0 |
| Simulated, $r$ = .5 | 16 + 8 | 5.1 | 16.4 | 6.4 | 16.1 | 80.4 | 59.4 | 56.0 |
| Simulated, $r$ = .8 | 26 + 12 | 9.0 | 24.1 | 12.7 | 21.7 | 21.1 | 10.8 | 9.4 |
| Simulated, $r$ = .8 | 16 + 8 | 10.3 | 24.0 | 13.6 | 24.1 | 62.3 | 40.0 | 36.6 |
| City requests | 26 + 12 | 6.8 [2.6, 11.3] | 13.2 [7.8, 19.8] | 7.2 [3.1, 12.8] | 13.5 [7.4, 20.0] | 74.9 | 64.0 | 61.8 |
| City requests | 16 + 8 | 5.4 [2.5, 8.6] | 18.3 [11.7, 25.9] | 7.2 [3.3, 11.4] | 17.1 [10.9, 24.3] | 87.0 | 74.4 | 72.2 |
| Product sales | 26 + 12 | 9.0 [7.2, 10.8] | 14.7 [11.8, 17.0] | 10.8 [8.6, 13.0] | 14.8 [12.4, 17.6] | 96.1 | 92.2 | 90.8 |
| Product sales | 16 + 8 | 6.6 [5.2, 8.1] | 16.3 [14.1, 18.4] | 7.7 [5.9, 9.4] | 16.3 [13.7, 18.7] | 96.5 | 93.5 | 92.0 |

*Notes*: Declared row B8. Percentage of windows read as better with nothing changed, start after the worst four weeks of the stretch: the series, seeds and starts of Table 5. "Windows it reads": those the version of the rule in that column reads. "Windows both read": those read with the four weeks left out and with them left in. Last three columns: percentage of windows read. Simulated: 2,000 series a row, one window each; a rate rests on the series read, between 189 and 1,965, and its interval is in the result file. Public sets: averaged within a series over its readable windows, a series with none left out (at most 13), [95% interval, whole series resampled]; not error rates. The city rows follow the corrected starts; as first reported they were 6.0, 12.4, 6.3 and 12.6 at 26 + 12 weeks, and 17.6 and 16.4 for the two columns with the weeks left in at 16 + 8.

With the four weeks left out the rule is within the yardstick in eleven of twelve rows, and outside at $r$ = .8 with 16 + 8 weeks (10.3% [8.7, 12.1]). With them left in it is within at $r$ of 0 and .2 and at $r$ = .5 with 26 + 12 weeks, and outside in the other seven rows, the four public rows among them (13.2% to 18.3%). Two qualifications are owed. At $r$ = .5 with 26 + 12 weeks the row rests on 700 series, 9.1% [7.2, 11.5]; the reference row of B7, which is the same selection on 20,000 other series, gives 11.0% [10.3, 11.7], outside the yardstick, and the larger run is the better estimate. And on the windows that both versions read, the rule with the weeks left out is outside in three rows and not in one: 12.7% and 13.6% at $r$ = .8, and 10.8% on product sales with 26 + 12 weeks. The row is a tabulation and not a test: its simulated figures follow from the result file of the first posting, and the declaration says so.

### Companion Computation Scripts

Every number above is produced by the programs published with the note, under an MIT licence, at <https://github.com/spectralbranding/orgschema-lab-papers>, in the folder `before-after-readings`. From that folder, `./reproduce.sh` runs the programs of Tables 2 to 8 in order: `study.py` (Tables 2, 3 and 5, the sign reading and Table 7), `added.py` (the four added rows: Table 4, the two-line columns of Table 5, the "read" columns of Tables 2 and 3, and Table 8), `planning.py` (Table 6) and `check.py` (the second program). `./reproduce.sh --declared` runs the rows declared on 30 December: `run_lengths.py` (the tests before the run), `repeated.py` (Table 9), `other_readings.py` (Tables 10 to 14), `past_start.py` (Tables 15 to 17), `check_declared.py` (their second program) and `compare_programs.py`. `emit_tables.py` writes Tables 2 to 17 from the result files, and `emit_declared.py` the 29 tables of the results file.

The programs of Tables 2 to 8 use the Python standard library only, and their run takes about five minutes; those of the declared rows need numpy, and one of them scipy, and take about fifteen. All seeds are fixed in the code. Python 3.9 or later is needed. On 31 December 2026, after the correction of the start (Method), the result files of Tables 2 to 8 were made under Python 3.9.6 and under 3.14.9, and the two sets are identical byte for byte. The copied programs reproduced the results of 28 December row for row. Since the first posting the intervals of the simulated rows have been recomputed as Wilson intervals and three cells of Table 5 have been corrected; no other rate of Tables 2 to 8 changed.

## Discussion

### What the Tables Do and Do Not Say

***The comparison a manager makes first is decided before the data are looked at.*** A change is rarely started in an ordinary week. It is started because the last month was bad. When that month is the worst of a record looked back on, four weeks against four cannot come out worse except at the edge of the record. Regression to the mean is the usual name for the effect [@campbell-1969-reforms-experiments; @morton-2003-effect-regression-mean], and the counting argument is the form it takes when the start is the worst of a list. A manager who acts in the week itself has chosen less strictly, by the worst month so far or by a month that was bad enough. Campbell [-@campbell-1969-reforms-experiments] put that case in one sentence: take the point that is the highest so far, and the next will on average be lower. For that choice the comparison says "better" more often than not and is not decided. Under the two such choices that were run it says "better" in 53.7% to 96.5% of simulated cases with nothing changed and in 60.3% to 75.8% on the public sets (Table 15). The rate is highest where neighbouring weeks are independent and lowest, near one half, where they correlate at .8. The practical reading is narrow. After a start chosen as the worst of a record, a "better" from that comparison carries next to no information about the change. After a start chosen from the past alone it is still said in more than half of cases in which nothing changed.

***The two-line rule behaves as its literature says, inside the conditions its literature studied.*** Under 5% false claims at low autocorrelation is the published result for the method [@fisher-2003-visual-aids-structured; @lanovaz-2017-using-dual-criteria; @falligant-2020-using-dual-criteria], on phases of 3 to 10 points. With 12 and 26 weeks before it is repeated here as about 5% or less: 1.1% to 5.2% of the windows read at $r$ of 0 and .2 on the larger runs. The rule's own screen does not extend that result to autocorrelated series. A lag-1 correlation estimated from 12 detrended weeks runs low. Marriott and Pope [-@marriott-1954-bias-estimation-autocorrelations] derived the bias of autocorrelations when the mean is estimated from the series, and said of further fitted constants, such as a trend, that the bias will generally be at least as serious; Huitema and McKean [-@huitema-1991-autocorrelation-estimation-inference] studied the estimators in small samples, and Turner et al. [-@turner-2021-evaluation-statistical-methods] found autocorrelation underestimated by every method they tried, most of all in series of fewer than 24 points. Table 8 measures what this does to a limit of .3. Where the screen lets such a series through, the rule claims a change in 8.0% to 20.7% of the windows it reads on the larger run (6.5% to 19.7% in Table 2). A reader of the rule's verdict on a figure that moves slowly should expect that rate, and should not expect the screen to have removed it. None of the other readings that were run removes it either: at $r$ = .5 and .8, on the windows the rule reads, one line of 52 is within the yardstick (Table 10). Counted over all windows, restricted likelihood is within on all eight simulated rows, because a search that did not converge counts as no claim.

***Leaving out the weeks that triggered the change lowers false "better", and on weakly autocorrelated series the rule without it stays within the yardstick.*** Both halves of that sentence were open before the row was run. At a correlation of .5 or more the low rates with the weeks left in rest largely on refusals, as in Table 2, and say little about the rule. On the windows read (Table 17) the rule with the weeks left in is outside the yardstick at $r$ = .5 with 16 + 8 weeks, at .8, and on all four public rows, and by the larger run also at $r$ = .5 with 26 + 12. With them left out it is outside in one row of twelve on the windows that version reads, and in three on the windows both versions read. The remedy has a cost when the selection is weaker than the one it was made for. Under a start chosen from the past alone, the rule with the weeks left out says "worse" in up to 37.0% of the windows it reads with nothing changed (Table 16). A likely reason on slowly moving series is that the lines then rest on the weeks before the bad month while the series is still near its bad level. That reason does not account for the sales set, which is nearly uncorrelated and says "worse" in 20.4% to 28.0%. The second half has an explanation in the rule's construction: a week counts only when it lies beyond both lines, and four bad weeks at the end of the record tilt the trend line toward "worse" while moving the average line little, so the average line still has to be cleared. Lanovaz and Primiani [-@lanovaz-2023-waiting-baseline-stability] studied the opposite selection, in which the start waits for a stable baseline. Cecil et al. [-@cecil-2018-investigating-association-alerts], on mortality alerts raised by a control chart, asked for the role of regression to the mean in chart-triggered action to be explored by simulation; Table 5 is a small instance for a single before-and-after reading and is not a study of an alert system.

***"Wait longer" is not advice for this rule.*** With 26 weeks before, weeks after beyond about 18 add almost nothing, and with 12 before they raise the smallest change found. Lanovaz and Primiani [-@lanovaz-2023-waiting-baseline-stability] found the same direction between 5 and 10 points after, and Manolov, Solanas and Sierra [-@manolov-2019-extrapolating-baseline-trend] describe the cause: a trend line carried further from the points it was drawn from. This is a property of a rule that extrapolates a line. It is not a property of before-and-after data. For regression analysis of an interrupted series, more points after keep adding power [@zhang-2011-simulation-based-power]. A longer record before the change helps under either method.

***A reading repeated every week claims more often.*** Read after every week and stopped at the first claim, the rule has claimed a change by week 26 on 5.5% to 13.5% of weakly autocorrelated series with nothing changed, where one reading at week 26 claims on 1.8% to 7.2% (Table 9). Up to week 12 the repeated reading stays within the yardstick on those series. That tests repeated on accumulating data raise the probability of a false claim above the nominal level is an old result [@armitage-1969-repeated-significance-tests, read in the abstract]; Table 9 gives its size for this rule. A manager who means to look each week should fix beforehand the week at which the reading counts.

***The chart column measures a signal read as a verdict.*** Its rates at $r$ = 0 agree with what the chart's own literature gives for short baselines. From a simulation by Neave, Wheeler [-@wheeler-2012-exact-answers-wrong] reports an average risk of a false alarm on a later value of 2% or less when the limits come from at least 10 values and of less than 1.0% from at least 20. Over a window, taking the weeks as independent, that is at most $1 - .98^{8} = .149$, or 14.9%, for 8 weeks and less than $1 - .99^{12} = .114$, or 11.4%, for 12; Table 2 has 12.5% and 10.1%, and the second program 11.6% and 8.9%. The industrial-statistics literature gives the same direction for limits estimated from few values [@quesenberry-1993-effect-sample-size].

The rows with autocorrelation bear on a disagreement inside that literature. Wheeler [-@wheeler-2017-autocorrelated-data] writes that autocorrelations between −.6 and .6 do not appreciably affect the computations of the chart; Maragah and Woodall [-@maragah-1992-effect-autocorrelation-retrospective] found more false alarms under positive autocorrelation, and Cryer and Ryan [-@cryer-1990-estimation-sigma-x] poor results from the moving range on correlated values. Here a window read as a verdict claims a change in 33.9% to 39.2% of simulated cases at $r$ = .5, against 10.1% to 12.5% at $r$ = 0. Maragah and Woodall's own figures can be set beside these: on a chart of 25 values with limits from the same 25, the share of charts with at least one signal under four runs rules is 15.8% with no autocorrelation, 35.7% at .2, 73.5% at .5 and 95.2% at .8. Their limits come from the points that are judged and the limits here from the weeks before, so the two sets of figures are not a check on each other. A reader of Wheeler's school will answer that a strongly autocorrelated series is a process that is changing, so that "nothing changed" is this note's description and not the chart's. The rates stand under either description as rates of the verdict "the change worked" when no change was made at the start.

None of this speaks against a chart used as its tradition describes: a signal, then a search for its cause, then evidence that the change lasts, on a baseline of 20 to 30 points [@benneyan-2003-statistical-process-control]. It says that the signal alone, from 12 or 26 weeks, is a poor ground for "it worked".

***The charts built to find small shifts are outside the yardstick at a correlation of .2, and at equal rates one of them finds smaller steps than the two-line rule.*** At the handbook's settings the cumulative-sum and exponentially weighted charts are within the yardstick on independent weeks, except the cumulative sum with $h$ = 4, and all are outside it at $r$ = .2 (Table 10). Their settings are given for a process monitored against known limits, and the limits here come from 12 or 26 weeks. For the weighted chart the direction is published: MacGregor and Harris [-@macgregor-1990-exponentially-weighted-moving] report an in-control run length that falls from 452 to 139 at a lag-1 autocorrelation of .22, and add that such a run length has no meaning when the mean is drifting, which is the objection of Wheeler's school from inside industrial statistics. Set to the same false-claim rate, the cumulative sum finds smaller steps than the two-line rule in four of six cases, and in no case does the rule find smaller steps than the cumulative sum (Table 12). That comparison needs each reading set on series of known correlation, which a manager cannot do. At $r$ = 0, and at $r$ = .2 with 26 + 12 weeks, the two-line rule at its own setting claims less often than 5% and needs a larger step than when it is set to 5%: 1.70 standard deviations against 1.42 at $r$ = 0 with 26 + 12 weeks. At $r$ = .5 its own setting claims more often than 5% (7.3% and 11.7%). At a given rate it is not the most sensitive of the readings compared.

***Regression reads the level at the start, and the rule counts weeks.*** Least squares and restricted likelihood are within the yardstick at $r$ of 0 and .2 at both lengths, and Turner et al. [-@turner-2021-evaluation-statistical-methods] advise the first for about 12 points or fewer and the second for longer series. At $r$ = .5 and .8 they are outside it on the windows read, like every other reading except the two-line rule at $r$ = .5 with 26 + 12 weeks. What a reading finds depends on the shape of the change (Table 13). A change that starts four weeks late is read as better by the regressions in 1.1% to 5.5% of cases, by the two-line rule in 10.3% to 23.0% and by the cumulative sums in 43.6% to 92.2%, each at its own false-claim rate, so this is not a ranking. The likely reason is in their construction: the regressions test the level at the start, the rule needs nearly every week after to count, and a cumulative sum adds up distances from the centre. A yearly wave of one standard deviation is enough to put the two-line rule outside the yardstick in three of four cases (Table 14), and its screen still reads 82.3% to 96.5% of such series.

### Scope

Outside Table 9 every rate in this note is for one reading, made once, at a number of weeks fixed before the change; Table 9 is for a manager who looks each week, and for the two-line rule only. Outside Tables 13 and 14 the simulated change is a permanent step and the simulated series have no season. The planning sentences apply to the two-line rule only. Tables 9 to 17 are a selection from the declared rows, all of which are reported in the results file.

### Limits

1. **No operational record of a company was used.** City requests and product sales stand in for the figures a manager reads. A study on plant or service records with dated, documented changes would say what these tables cannot.
2. **No claim about cause.** A reading of "better" says that the weeks after differ from the weeks before.
3. **The public series are not a null.** They can contain real changes and seasons, and the series of one set share a calendar, so the intervals are too narrow. A yearly wave was simulated (Table 14). The public sets were not read with their season removed: 52 and 104 weeks are too few to estimate a yearly season from the series themselves.
4. **Two parameters were tuned.** The limit of .3 and the minimum of one item a week were chosen after their effect was seen. Rates involving the screen describe the rule as tuned. The row that would test both on a set not used to tune them was declared and could not be run (Limit 7).
5. **The first posting was not registered publicly.** Its first program preceded its results, and four rows were declared before they were run; both dates rest on the history of a working repository that is not public. The rows of 30 December 2026 were declared in a public commit. Their programs were committed before the run in the same repository, so for the order of programs and run a reader has the author's word.
6. **The search was open-source only,** and nobody outside the author's practice reviewed the text. The sources of Table 1 were read for the passages relied on and not from first page to last.
7. **Two declared rows were not run.** They need a public set of 430 interrupted series [@turner-2023-interrupted-time-series]. The host that serves its files did not answer on 30 and 31 December 2026. Nothing of the set was downloaded or opened, no program for the two rows was written, and no other set was put in their place. They are owed, and will be added to the results file when they are run.
8. **The repeated reading is for the two-line rule only.** The other charts and the regressions were not read every week. The two chart readings of Table 2 are cumulative as they stand.
9. **Other shapes at two correlations.** The late step, the fading change and the yearly wave were simulated at $r$ of 0 and .2 only. A change of spread was not simulated. Outside two rows of Table 7 the simulated series have no trend, so what the rule's trend line costs and what it protects against are not separated.
10. **The other readings were run at settings fixed beforehand, and some settings are choices.** The cumulative-sum and weighted charts are at the handbook's settings and were not tuned to these lengths. The Prais–Winsten rows use an estimate of the correlation whose divisor differs from the source's (Method), and were not run again. The restricted-likelihood rows depend on how a search that ends at a bound is counted; both readings are given. The weighted chart and the regressions have no published test value and rest on the second program, which covers rows B2 and B4 only; rows B3, B5, B7 and B8 have none. Methods that fit a time-series model were not run. Nor was the chart as its tradition teaches it, with a search for the cause and a check that the change lasts.
11. **Equal rates were set on series of known correlation.** Table 12 matches the readings at 5% on simulated series, at $r$ up to .5. A manager does not know the correlation, and the row does not say what a reading set in this way would do on a record. Three readings have settings in whole numbers and were not matched. Table 3 still compares readings each at its own rate.
12. **An interest to declare.** The two-line rule in the form studied is used in the author's advisory practice. The note is not evidence for any other claim of that practice.
13. **Three selections of the start, of many.** The counting argument and Tables 4, 5 and 17 are for the worst four weeks of a whole stretch, chosen with the weeks after it in view. Tables 15 and 16 are for two selections from the past alone. A manager's own trigger may be neither, and under those two selections 9.0% to 54.1% of stretches have no start and give no window.
14. **The simulated cases of the first program share one seed.** Its eight cases start from the same seed, and one of its rows is a low draw (Results). Except for Table 17, which uses the series of Table 5, the programs of the declared rows use other seeds and 20,000 or 40,000 series a case; where they repeat a row of Table 2 or of Table 17 they are the better estimates, and for one row of Table 17 the larger run is on the other side of the yardstick (Results). The first program was not run again with other seeds.

## Data and Code Availability

The programs, the result tables, both declarations and the results file of the second are openly available at <https://github.com/spectralbranding/orgschema-lab-papers/tree/main/before-after-readings>, the code under an MIT licence. The fixed weekly extract of the city set and a copy of the result tables are archived as a dataset under CC BY 4.0 at [10.57967/hf/12875](https://doi.org/10.57967/hf/12875). The city data are from NYC Open Data, set `erm2-nwe9` [@nyc-2026-311-service-requests], downloaded on 29 December 2026; the source is updated daily and past records can be corrected, which is why the extract is kept; `reproduce.sh` downloads it from the dataset and compares its checksum. The sales data are from the UCI Machine Learning Repository under CC BY 4.0 [@tan-2014-sales-transactions-weekly] and are downloaded by `reproduce.sh`, which compares the file's checksum, and are not redistributed.

## Acknowledgments

AI assistants (Claude Fable 5.2, Gemini 4 Argon, Grok 4.7) were used for initial literature search, for software development — implementing and running the companion computation scripts that reproduce the paper's reported numerical and simulation results — and for editorial refinement; all theoretical claims, propositions, and interpretations are the author's sole responsibility. The literature search included search-grounded queries to language models, and every source they named was checked against its Crossref or DataCite record before it was cited. A language model was also asked to criticise the first tables, and the rows added on 29 December answer that criticism. This work received no external funding.

## CRediT contributions

Conceptualization, methodology, software, formal analysis, investigation, writing — original draft, writing — review and editing: Dmitry Zharnikov.

## References

::: {#refs}
:::
