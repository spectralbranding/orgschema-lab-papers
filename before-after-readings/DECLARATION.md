# Rows declared before the rerun

This is a copy of the declaration written on 29 December 2026, after the first results had been seen
and before the programs were copied into this repository and run again. The original was committed
to the author's working repository, which is not public; its opening paragraph (administrative
references) is left out here, two references to the first results file are reworded, and nothing
else is changed. A reader therefore has the author's word for the order of events. Every row below
is reported in the paper whatever it shows.

## What was already seen when this was written

- The first results file (253 rows) and the research note written from it, in full. Every figure the existing tables hold.
- The share of series the two-line rule agrees to read (the `read` column of that file), which is
  row R4 below. For a true correlation of 0.5 it is 43.0% at 26 + 12 weeks and 74.3% at 12 + 8;
  for 0.8, 11.7% and 56.6%. R4 is therefore a row already computed and now reported, not a new one.
- Nothing of R1, R2 or D1.

## Rows

All rows use the series, seeds and windows of the existing rows they sit beside. No existing row
changes. The limit written into the first program before its first run stays the yardstick: a rule
is acceptable when, with nothing changed, it claims a change in either direction in at most 10% of
cases from a random start, and "better" in at most 10% after the worst month.

**D0. Reproduction.** The copied programs, with labels renamed and the rule shipped beside them,
give the first results file again: identical for the simulated series and the sales set; the city
file is live and may differ a little. If they do not, the difference is reported before anything
else is run.

**D1. The count behind the worst-month comparison.** For every window with the start after the
worst four weeks: whether the start is one of the last four candidate starts (the only starts
whose following four weeks are not themselves a candidate); whether the two four-week averages are
equal; and the rate of "better" for four weeks against four inside and outside that slice.
Expected by the argument, and stated here so that it can fail: outside the slice the rate is 100%
less ties.

**R1. The two-line rule with the four weeks left in.** Under the start after the worst month, the
two-line rule read as if no bad spell were known, so that the four worst weeks stay in its lines.
Rate of "better", beside the existing row where they are left out; 26 + 12 and 16 + 8; simulated
(all four correlations), city and sales. Reading: above 10% where the existing row is under it
means the omission is what keeps the rule within the limit; at or under 10% means the omission is
not needed for that.

**R2. Every reading on the series the two-line rule agrees to read.** Random start, with nothing
changed and with a step of 1.5 spreads: the rates of the sign reading and of both chart readings
on the windows where the two-line rule made a reading, beside their rates on all windows; and the
two-line rule's own rates on the windows it read (its existing rows count a refusal as no claim
and as not found). Public sets: averaged within a series over its readable windows, then over
series; a series with no readable window is left out and counted.

**R4. How many series pass the limit on neighbour correlation.** The share of simulated series, by
true correlation (0, 0.2, 0.5, 0.8), whose weeks before pass the limit of 0.3: at 26 and at 12
weeks. Already in the results file; see above.

## Not run, and said so in the paper

The run rule alone without the limits; CUSUM and EWMA charts; a regression test; a reading repeated
every week until the first claim; simulated series with a season. The comparison in which the
chart's limits are widened until it claims as seldom as the two-line rule is removed from the
paper, not rerun.

## Figures

Every figure in the paper comes from this repository's run of its own copies. The interval for a
public set resamples whole series; each series contributes the average of its windows (20 for a
random start, 10 after the worst month).
