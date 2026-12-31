**Table D1.** Run Lengths With Nothing Changed, Centre and Sigma Known, Beside the Published Figures.

| Reading | Published | Source | Estimate | Standard error | Within three standard errors |
|---|---|---|---|---|---|
| chart, limits | 370.4 | Champ and Woodall 1987, Table 1 | 370.11 | 0.58 | yes |
| chart, limits and run | 152.73 | Champ and Woodall 1987, Table 1 | 152.87 | 0.24 | yes |
| chart, all four | 91.75 | Champ and Woodall 1987, Table 1 | 91.89 | 0.14 | yes |
| cusum one-sided, k 0.5, h 4 | 336.0 | NIST/SEMATECH handbook 6.3.2.3.1 | 335.94 | 0.53 | yes |
| cusum one-sided, k 0.5, h 5 | 930.0 | NIST/SEMATECH handbook 6.3.2.3.1 | 929.85 | 1.46 | yes |

*Notes*: Average number of independent normal values up to the first signal; 400000 runs a line, seed 25 (`run_lengths.py`).

**Table D2.** Rates on Which the First and the Second Program Disagree Beyond Their Intervals.

| Row | Series | Weeks | Reading | Windows | Step | Week | Rate | First program | Second program |  |
|---|---|---|---|---|---|---|---|---|---|---|
| B2 | Simulated, r = .5 | 12+26 | chart, limits | all | 0 | 18 | either | 52.66 [51.97, 53.35] | 53.85 [53.36, 54.34] | DISAGREE |
| B4 | Simulated, r = 0 | 26+12 | two-line rule | all | 0 |  | better | 0.54 [0.45, 0.65] | 0.38 [0.32, 0.45] | DISAGREE |

*Notes*: 952 rates are given by both programs (`declared_check.csv`); 2 are marked. Two rates disagree when their 95% Wilson intervals do not overlap. First program: 20,000 series a case; second: 40,000, another seed.

**Table D3.** A Claim by Week 8, 12, 18 and 26 When the Rule Is Read Every Week, Beside a Single Reading at That Week, on the Windows the Two-Line Rule Reads.

| Series | Weeks | By week 8 | By week 12 | By week 18 | By week 26 | Single, week 8 | Single, week 12 | Single, week 18 | Single, week 26 |
|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+26 | 2.1 | 2.9 | 4.7 | 5.5 | 2.1 | 1.1 | 2.4 | 1.8 |
| Simulated, r = 0 | 12+26 | 2.7 | 3.8 | 6.5 | 8.0 | 2.7 | 1.6 | 4.0 | 3.8 |
| Simulated, r = .2 | 26+26 | 3.8 | 5.2 | 8.2 | 9.7 | 3.8 | 2.3 | 4.5 | 3.9 |
| Simulated, r = .2 | 12+26 | 4.9 | 6.8 | **11.3** | **13.5** | 4.9 | 3.8 | 7.4 | 7.2 |
| Simulated, r = .5 | 26+26 | **10.0** | **13.2** | **19.6** | **22.8** | **10.0** | 7.1 | **11.4** | **10.4** |
| Simulated, r = .5 | 12+26 | **11.6** | **15.1** | **21.9** | **25.6** | **11.6** | 9.4 | **15.1** | **15.0** |
| Simulated, r = .8 | 26+26 | **22.3** | **27.4** | **37.2** | **42.6** | **22.3** | **20.5** | **26.7** | **26.2** |
| Simulated, r = .8 | 12+26 | **20.6** | **25.4** | **35.2** | **40.4** | **20.6** | **19.3** | **26.1** | **26.2** |
| City requests | 26+26 | **15.2** | **19.7** | **27.5** | **33.1** | **15.2** | **16.0** | **21.0** | **23.3** |
| City requests | 12+26 | **12.1** | **15.9** | **24.4** | **28.8** | **12.1** | **13.0** | **20.0** | **22.0** |
| Product sales | 26+26 | **27.7** | **33.8** | **43.2** | **46.2** | **27.7** | **25.8** | **35.1** | **26.7** |
| Product sales | 12+26 | 8.8 | **12.9** | **23.0** | **28.6** | 8.8 | 9.7 | **19.3** | **21.4** |

*Notes*: Percentage of series with a claim in either direction, nothing changed; weeks are before + the 26 weeks after that are read one by one. Bold: above 10%. Intervals, and the share read as better alone, are in `declared_b2.csv`.

**Table D4.** A Claim by Week 8, 12, 18 and 26 When the Rule Is Read Every Week, Beside a Single Reading at That Week, Over All Windows.

| Series | Weeks | By week 8 | By week 12 | By week 18 | By week 26 | Single, week 8 | Single, week 12 | Single, week 18 | Single, week 26 |
|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+26 | 2.1 | 2.9 | 4.7 | 5.4 | 2.1 | 1.0 | 2.3 | 1.8 |
| Simulated, r = 0 | 12+26 | 2.6 | 3.6 | 6.3 | 7.8 | 2.6 | 1.6 | 3.9 | 3.7 |
| Simulated, r = .2 | 26+26 | 3.4 | 4.5 | 7.2 | 8.5 | 3.4 | 2.0 | 3.9 | 3.4 |
| Simulated, r = .2 | 12+26 | 4.5 | 6.2 | **10.3** | **12.3** | 4.5 | 3.4 | 6.8 | 6.6 |
| Simulated, r = .5 | 26+26 | 4.3 | 5.7 | 8.4 | 9.8 | 4.3 | 3.1 | 4.9 | 4.5 |
| Simulated, r = .5 | 12+26 | 8.8 | **11.5** | **16.6** | **19.4** | 8.8 | 7.1 | **11.5** | **11.4** |
| Simulated, r = .8 | 26+26 | 2.5 | 3.1 | 4.2 | 4.8 | 2.5 | 2.3 | 3.0 | 3.0 |
| Simulated, r = .8 | 12+26 | **11.9** | **14.7** | **20.4** | **23.4** | **11.9** | **11.2** | **15.1** | **15.2** |
| City requests | 26+26 | 9.2 | **11.6** | **16.4** | **19.4** | 9.2 | 8.8 | **11.8** | **12.6** |
| City requests | 12+26 | **10.6** | **13.7** | **21.0** | **24.4** | **10.6** | **11.2** | **17.0** | **18.4** |
| Product sales | 26+26 | **27.1** | **33.1** | **42.2** | **45.2** | **27.1** | **25.2** | **34.4** | **26.1** |
| Product sales | 12+26 | 8.6 | **12.5** | **22.4** | **27.6** | 8.6 | 9.4 | **18.8** | **20.8** |

*Notes*: Percentage of series with a claim in either direction, nothing changed; weeks are before + the 26 weeks after that are read one by one. Bold: above 10%. Intervals, and the share read as better alone, are in `declared_b2.csv`.

**Table D5.** The Two Chart Readings at the Same Four Weeks, for Reference.

| Series | Weeks | Limits, week 8 | Limits, week 12 | Limits, week 18 | Limits, week 26 | Limits and run, week 8 | Limits and run, week 12 | Limits and run, week 18 | Limits and run, week 26 |
|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+26 | 6.0 | 8.6 | 12.2 | 16.0 | 7.4 | 11.9 | 18.2 | 25.4 |
| Simulated, r = 0 | 12+26 | 11.3 | 15.1 | 19.6 | 24.4 | 13.2 | 19.3 | 27.2 | 35.7 |
| Simulated, r = .2 | 26+26 | 11.1 | 15.5 | 21.4 | 27.9 | 13.6 | 21.5 | 31.7 | 43.1 |
| Simulated, r = .2 | 12+26 | 17.3 | 22.9 | 29.4 | 35.6 | 20.4 | 29.9 | 41.3 | 52.3 |
| Simulated, r = .5 | 26+26 | 28.1 | 37.4 | 48.5 | 59.3 | 33.1 | 47.3 | 63.4 | 76.8 |
| Simulated, r = .5 | 12+26 | 33.3 | 42.7 | 52.7 | 61.8 | 39.2 | 53.3 | 67.9 | 79.5 |
| Simulated, r = .8 | 26+26 | 61.9 | 74.2 | 84.6 | 92.1 | 67.1 | 80.9 | 91.3 | 97.0 |
| Simulated, r = .8 | 12+26 | 61.9 | 73.8 | 83.9 | 91.0 | 67.5 | 81.4 | 91.5 | 97.1 |
| City requests | 26+26 | 37.8 | 46.2 | 56.6 | 65.6 | 47.3 | 61.2 | 74.2 | 85.3 |
| City requests | 12+26 | 36.4 | 46.4 | 56.4 | 63.7 | 46.3 | 60.4 | 74.1 | 85.2 |
| Product sales | 26+26 | 9.3 | 12.4 | 16.8 | 27.2 | 30.7 | 40.8 | 53.8 | 65.1 |
| Product sales | 12+26 | 22.5 | 29.3 | 34.5 | 38.0 | 28.5 | 43.0 | 58.2 | 69.7 |

*Notes*: Percentage of series with a signal in either direction among the weeks after so far, all windows.

**Table D6.** With Nothing Changed, the Rate of Claims in Either Direction, on the Windows the Two-Line Rule Reads: Charts.

| Series | Weeks | Two-line rule | Chart, limits | Chart, limits and run | Run alone | Run-chart rules | Cusum, h = 4 | Cusum, h = 5 | Weighted, λ = 0.2 | Weighted, λ = 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 1.1 | 8.3 | **11.7** | 3.7 | 6.0 | **12.3** | 6.1 | 6.0 | 7.2 |
| Simulated, r = 0 | 12+8 | 2.8 | **10.6** | **12.4** | 2.2 | 5.9 | **12.8** | 7.2 | 7.5 | 9.3 |
| Simulated, r = .2 | 26+12 | 2.2 | **14.2** | **20.1** | 7.4 | **16.3** | **28.1** | **17.1** | **16.5** | **18.7** |
| Simulated, r = .2 | 12+8 | 5.2 | **15.5** | **19.1** | 4.7 | **11.3** | **24.5** | **15.9** | **16.0** | **18.6** |
| Simulated, r = .5 | 26+12 | 8.0 | **33.6** | **44.2** | **21.0** | **42.9** | **62.0** | **50.2** | **48.1** | **51.5** |
| Simulated, r = .5 | 12+8 | **11.8** | **31.8** | **38.2** | **13.5** | **28.9** | **51.2** | **40.4** | **40.0** | **43.2** |
| Simulated, r = .8 | 26+12 | **18.6** | **70.6** | **78.0** | **48.6** | **75.7** | **88.6** | **83.6** | **82.6** | **84.5** |
| Simulated, r = .8 | 12+8 | **20.7** | **59.6** | **65.7** | **32.4** | **57.1** | **77.8** | **70.7** | **70.2** | **73.0** |
| City requests | 26+12 | **16.8** [12.0, 21.8] | **46.1** [38.6, 54.8] | **62.8** [55.2, 70.5] | **40.0** [32.7, 46.6] | **54.6** [48.2, 61.1] | **66.6** [60.1, 72.8] | **58.0** [50.9, 65.3] | **57.8** [50.9, 64.9] | **59.6** [52.3, 66.4] |
| City requests | 12+8 | **16.5** [13.5, 20.3] | **39.0** [33.9, 44.4] | **47.4** [42.2, 52.8] | **21.1** [16.7, 25.5] | **37.2** [31.8, 42.6] | **54.5** [49.3, 59.5] | **45.5** [39.8, 51.3] | **46.6** [41.2, 52.4] | **48.7** [43.1, 54.6] |
| Product sales | 26+12 | 7.3 [5.8, 9.0] | **10.2** [8.2, 12.0] | **25.1** [22.6, 27.3] | **16.7** [14.8, 18.8] | **27.5** [24.6, 30.5] | **31.4** [28.7, 34.4] | **22.0** [19.7, 24.7] | **20.1** [17.6, 22.5] | **20.1** [17.9, 22.4] |
| Product sales | 12+8 | 7.0 [6.0, 8.0] | **17.6** [15.9, 19.3] | **23.4** [21.6, 25.1] | 7.5 [6.5, 8.5] | **14.2** [12.7, 15.8] | **26.1** [24.2, 28.2] | **17.9** [16.3, 19.6] | **18.4** [16.6, 19.9] | **20.5** [18.7, 22.4] |

*Notes*: Bold: above 10%. Percentage of windows; public sets with [95% interval, whole series resampled]. `declared_b4.csv` has the other columns.

**Table D7.** With Nothing Changed, the Rate of Claims in Either Direction, on the Windows the Two-Line Rule Reads: Regressions.

| Series | Weeks | Regression, OLS | Regression, Prais–Winsten | Regression, REML | Regression, REML, end value kept |
|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 5.0 | 8.2 | 6.3 | 6.3 |
| Simulated, r = 0 | 12+8 | 5.0 | **11.1** | 7.9 | 8.1 |
| Simulated, r = .2 | 26+12 | 9.6 | **10.0** | 7.1 | 7.1 |
| Simulated, r = .2 | 12+8 | 9.0 | **13.8** | 9.1 | 9.5 |
| Simulated, r = .5 | 26+12 | **24.4** | **17.9** | **12.3** | **12.4** |
| Simulated, r = .5 | 12+8 | **19.6** | **20.9** | **11.5** | **12.0** |
| Simulated, r = .8 | 26+12 | **44.3** | **30.9** | **19.4** | **19.4** |
| Simulated, r = .8 | 12+8 | **31.4** | **28.5** | **12.8** | **13.4** |
| City requests | 26+12 | **23.5** [17.4, 29.5] | **20.1** [15.4, 25.4] | **12.4** [9.4, 15.7] | **12.8** [9.7, 16.6] |
| City requests | 12+8 | **15.4** [12.1, 18.5] | **19.2** [15.9, 22.7] | **10.3** [8.1, 12.9] | **10.7** [8.0, 13.0] |
| Product sales | 26+12 | **12.3** [10.5, 14.1] | **13.7** [12.1, 15.4] | **10.4** [9.1, 11.8] | **10.4** [9.0, 11.7] |
| Product sales | 12+8 | 7.1 [6.3, 8.0] | **12.8** [11.8, 13.9] | 9.4 [8.4, 10.3] | 9.8 [8.9, 10.7] |

*Notes*: Bold: above 10%. Percentage of windows; public sets with [95% interval, whole series resampled]. `declared_b4.csv` has the other columns.

**Table D8.** With Nothing Changed, the Rate of Claims in Either Direction, Over All Windows: Charts.

| Series | Weeks | Two-line rule | Chart, limits | Chart, limits and run | Run alone | Run-chart rules | Cusum, h = 4 | Cusum, h = 5 | Weighted, λ = 0.2 | Weighted, λ = 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 1.0 | 8.8 | **12.2** | 3.7 | 6.4 | **12.8** | 6.4 | 6.3 | 7.6 |
| Simulated, r = 0 | 12+8 | 2.7 | **11.4** | **13.2** | 2.2 | 6.2 | **13.6** | 7.7 | 8.1 | 9.9 |
| Simulated, r = .2 | 26+12 | 1.9 | **15.8** | **21.7** | 7.5 | **18.9** | **29.9** | **18.5** | **17.8** | **20.3** |
| Simulated, r = .2 | 12+8 | 4.8 | **17.1** | **20.5** | 4.6 | **12.2** | **26.1** | **17.2** | **17.2** | **20.0** |
| Simulated, r = .5 | 26+12 | 3.5 | **38.0** | **48.0** | **21.3** | **55.8** | **65.4** | **53.4** | **51.3** | **54.7** |
| Simulated, r = .5 | 12+8 | 9.0 | **34.0** | **40.1** | **13.4** | **32.3** | **52.8** | **42.1** | **41.5** | **45.1** |
| Simulated, r = .8 | 26+12 | 2.1 | **73.6** | **80.4** | **50.4** | **87.0** | **90.3** | **85.4** | **84.1** | **86.0** |
| Simulated, r = .8 | 12+8 | **12.1** | **61.3** | **67.2** | **33.3** | **62.0** | **78.6** | **71.7** | **71.2** | **73.7** |
| City requests | 26+12 | 9.2 [6.7, 11.8] | **49.5** [42.3, 56.0] | **63.8** [58.2, 69.5] | **40.3** [34.7, 46.6] | **61.5** [54.8, 68.1] | **68.9** [63.1, 75.5] | **61.4** [54.9, 67.4] | **61.0** [53.6, 67.1] | **61.2** [54.5, 67.5] |
| City requests | 12+8 | **13.2** [10.8, 15.6] | **39.9** [34.0, 45.3] | **48.4** [42.9, 53.6] | **22.2** [17.9, 26.4] | **38.9** [33.8, 45.2] | **56.2** [50.7, 61.8] | **46.7** [40.4, 52.5] | **48.1** [42.2, 53.1] | **50.3** [45.3, 55.9] |
| Product sales | 26+12 | 4.8 [4.0, 5.7] | **11.0** [9.1, 13.0] | **24.4** [22.1, 27.1] | **15.1** [13.2, 17.0] | **27.5** [24.5, 30.4] | **30.7** [28.2, 33.6] | **20.9** [18.7, 23.2] | **19.4** [17.1, 21.7] | **19.5** [17.4, 21.9] |
| Product sales | 12+8 | 6.4 [5.7, 7.3] | **18.6** [17.2, 20.1] | **24.5** [22.9, 26.3] | 8.0 [6.9, 8.9] | **14.7** [13.3, 16.1] | **27.2** [25.3, 29.0] | **18.6** [16.9, 20.3] | **19.0** [17.4, 20.7] | **21.2** [19.4, 22.9] |

*Notes*: Bold: above 10%. Percentage of windows; public sets with [95% interval, whole series resampled]. `declared_b4.csv` has the other columns.

**Table D9.** With Nothing Changed, the Rate of Claims in Either Direction, Over All Windows: Regressions.

| Series | Weeks | Regression, OLS | Regression, Prais–Winsten | Regression, REML | Regression, REML, end value kept |
|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 5.0 | 8.1 | 6.3 | 6.3 |
| Simulated, r = 0 | 12+8 | 5.0 | **10.9** | 7.8 | 8.1 |
| Simulated, r = .2 | 26+12 | 9.4 | 9.3 | 6.7 | 6.7 |
| Simulated, r = .2 | 12+8 | 8.9 | **13.1** | 8.7 | 9.2 |
| Simulated, r = .5 | 26+12 | **21.4** | **12.1** | 8.5 | 8.6 |
| Simulated, r = .5 | 12+8 | **18.4** | **17.7** | 9.6 | **10.5** |
| Simulated, r = .8 | 26+12 | **37.9** | **13.4** | 7.2 | 7.9 |
| Simulated, r = .8 | 12+8 | **29.0** | **21.0** | 8.7 | **10.1** |
| City requests | 26+12 | **23.3** [19.3, 27.0] | **15.9** [13.0, 19.0] | **11.1** [8.6, 13.4] | **11.4** [8.9, 13.7] |
| City requests | 12+8 | **14.9** [12.1, 17.8] | **17.3** [14.4, 20.3] | 9.3 [7.0, 11.6] | **10.3** [8.0, 12.9] |
| Product sales | 26+12 | 9.3 [8.1, 10.6] | **11.6** [10.5, 12.7] | 8.9 [7.8, 9.9] | 8.9 [7.9, 9.9] |
| Product sales | 12+8 | 6.9 [6.2, 7.8] | **12.3** [11.3, 13.3] | 9.1 [8.2, 9.9] | 9.6 [8.8, 10.6] |

*Notes*: Bold: above 10%. Percentage of windows; public sets with [95% interval, whole series resampled]. `declared_b4.csv` has the other columns.

**Table D10.** A Step of 1.5 to the Better, the Share Read as Better, on the Windows the Two-Line Rule Reads: Charts.

| Series | Weeks | Two-line rule | Chart, limits | Chart, limits and run | Run alone | Run-chart rules | Cusum, h = 4 | Cusum, h = 5 | Weighted, λ = 0.2 | Weighted, λ = 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 70.0 | 55.1 | 85.6 | 71.5 | 70.3 | 97.5 | 95.3 | 93.6 | 91.3 |
| Simulated, r = 0 | 12+8 | 57.6 | 46.6 | 73.9 | 56.2 | 61.0 | 86.1 | 78.2 | 77.7 | 76.1 |
| Simulated, r = .2 | 26+12 | 67.5 | 67.6 | 88.5 | 72.3 | 75.8 | 97.7 | 95.9 | 95.2 | 94.0 |
| Simulated, r = .2 | 12+8 | 56.2 | 56.0 | 77.4 | 58.5 | 63.9 | 87.9 | 82.2 | 82.2 | 81.5 |
| City requests | 26+12 | 50.0 [46.9, 53.0] | 65.4 [61.8, 69.2] | 78.3 [75.1, 81.5] | 64.2 [61.3, 67.0] | 74.0 [70.5, 77.7] | 85.0 [81.7, 88.3] | 83.4 [80.2, 86.7] | 83.8 [80.3, 87.0] | 83.5 [80.1, 86.5] |
| City requests | 12+8 | 44.5 [42.3, 46.8] | 57.5 [53.8, 61.1] | 72.0 [69.6, 74.3] | 53.9 [51.2, 56.4] | 60.6 [58.2, 63.2] | 77.6 [74.9, 80.3] | 72.8 [70.3, 75.2] | 72.7 [70.3, 75.3] | 72.4 [70.0, 74.9] |
| Product sales | 26+12 | 57.0 [55.4, 58.6] | 51.5 [49.3, 53.7] | 80.8 [79.4, 82.0] | 71.8 [70.3, 73.3] | 75.9 [74.4, 77.4] | 89.3 [88.2, 90.5] | 85.4 [84.1, 86.8] | 84.9 [83.5, 86.2] | 83.1 [81.6, 84.5] |
| Product sales | 12+8 | 49.0 [48.0, 50.0] | 45.6 [44.2, 46.9] | 70.6 [69.5, 71.6] | 54.2 [53.3, 55.2] | 59.2 [58.2, 60.2] | 81.0 [80.1, 81.9] | 74.0 [73.1, 74.9] | 73.6 [72.5, 74.6] | 73.1 [72.1, 74.2] |

*Notes*: Each reading at its own false-claim rate. Percentage of windows; public sets with [95% interval, whole series resampled]. `declared_b4.csv` has the other columns.

**Table D11.** A Step of 1.5 to the Better, the Share Read as Better, on the Windows the Two-Line Rule Reads: Regressions.

| Series | Weeks | Regression, OLS | Regression, Prais–Winsten | Regression, REML | Regression, REML, end value kept |
|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 57.6 | 63.5 | 57.4 | 57.4 |
| Simulated, r = 0 | 12+8 | 35.4 | 47.3 | 38.6 | 38.9 |
| Simulated, r = .2 | 26+12 | 58.6 | 57.0 | 50.3 | 50.3 |
| Simulated, r = .2 | 12+8 | 41.1 | 46.1 | 36.8 | 37.4 |
| City requests | 26+12 | 56.1 [54.2, 57.8] | 53.0 [51.0, 55.2] | 45.0 [42.6, 47.4] | 45.9 [43.1, 48.2] |
| City requests | 12+8 | 39.2 [37.5, 40.8] | 42.3 [40.8, 43.8] | 30.7 [28.2, 33.0] | 32.1 [30.0, 34.3] |
| Product sales | 26+12 | 55.2 [54.6, 55.7] | 57.8 [56.8, 58.8] | 51.4 [50.3, 52.4] | 51.4 [50.3, 52.6] |
| Product sales | 12+8 | 32.6 [31.9, 33.5] | 42.3 [41.4, 43.1] | 33.6 [32.8, 34.5] | 34.2 [33.3, 35.2] |

*Notes*: Each reading at its own false-claim rate. Percentage of windows; public sets with [95% interval, whole series resampled]. `declared_b4.csv` has the other columns.

**Table D12.** A Step of 1.5 to the Better, the Share Read as Better, Over All Windows: Charts.

| Series | Weeks | Two-line rule | Chart, limits | Chart, limits and run | Run alone | Run-chart rules | Cusum, h = 4 | Cusum, h = 5 | Weighted, λ = 0.2 | Weighted, λ = 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 68.5 | 55.8 | 85.8 | 71.4 | 70.7 | 97.5 | 95.4 | 93.7 | 91.4 |
| Simulated, r = 0 | 12+8 | 55.9 | 47.7 | 74.4 | 56.2 | 61.3 | 86.4 | 78.7 | 78.2 | 76.6 |
| Simulated, r = .2 | 26+12 | 59.3 | 69.8 | 89.3 | 72.5 | 77.4 | 97.9 | 96.2 | 95.6 | 94.4 |
| Simulated, r = .2 | 12+8 | 51.5 | 57.8 | 78.2 | 58.5 | 64.5 | 88.5 | 82.9 | 83.0 | 82.4 |
| City requests | 26+12 | 31.7 [27.6, 35.9] | 71.2 [67.7, 74.7] | 83.2 [81.0, 85.3] | 66.5 [64.3, 69.0] | 77.4 [74.4, 80.3] | 88.2 [85.9, 90.3] | 86.0 [83.8, 88.4] | 86.0 [83.6, 88.1] | 86.0 [83.9, 88.3] |
| City requests | 12+8 | 37.7 [35.8, 39.9] | 59.0 [55.5, 62.2] | 72.6 [70.3, 74.7] | 55.0 [52.6, 57.3] | 62.5 [60.3, 64.9] | 78.5 [76.2, 80.9] | 73.8 [71.8, 75.7] | 73.7 [71.6, 76.1] | 73.6 [71.2, 75.9] |
| Product sales | 26+12 | 52.6 [50.8, 54.5] | 52.6 [50.4, 54.6] | 81.6 [80.3, 82.8] | 72.3 [70.8, 73.6] | 76.3 [74.8, 77.9] | 90.3 [89.2, 91.3] | 86.5 [85.2, 87.8] | 85.9 [84.6, 87.2] | 84.3 [82.9, 85.7] |
| Product sales | 12+8 | 46.3 [45.3, 47.3] | 46.9 [45.5, 48.5] | 71.3 [70.4, 72.3] | 54.7 [53.8, 55.7] | 59.9 [59.1, 60.8] | 81.3 [80.4, 82.2] | 74.5 [73.5, 75.3] | 74.1 [73.2, 75.2] | 73.6 [72.6, 74.6] |

*Notes*: Each reading at its own false-claim rate. Percentage of windows; public sets with [95% interval, whole series resampled]. `declared_b4.csv` has the other columns.

**Table D13.** A Step of 1.5 to the Better, the Share Read as Better, Over All Windows: Regressions.

| Series | Weeks | Regression, OLS | Regression, Prais–Winsten | Regression, REML | Regression, REML, end value kept |
|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 57.6 | 63.1 | 57.0 | 57.0 |
| Simulated, r = 0 | 12+8 | 35.4 | 46.8 | 38.1 | 38.5 |
| Simulated, r = .2 | 26+12 | 58.4 | 55.6 | 48.7 | 48.7 |
| Simulated, r = .2 | 12+8 | 40.7 | 44.9 | 35.4 | 36.5 |
| City requests | 26+12 | 55.5 [54.3, 56.7] | 51.0 [49.5, 52.7] | 42.9 [40.7, 44.7] | 45.0 [43.1, 47.3] |
| City requests | 12+8 | 39.4 [37.7, 40.8] | 41.1 [39.5, 42.7] | 29.0 [26.4, 31.2] | 32.4 [30.5, 34.2] |
| Product sales | 26+12 | 55.4 [54.9, 55.9] | 57.3 [56.3, 58.1] | 50.6 [49.6, 51.7] | 50.6 [49.5, 51.8] |
| Product sales | 12+8 | 32.5 [31.7, 33.3] | 41.6 [40.6, 42.5] | 33.0 [32.2, 34.0] | 33.8 [32.9, 34.6] |

*Notes*: Each reading at its own false-claim rate. Percentage of windows; public sets with [95% interval, whole series resampled]. `declared_b4.csv` has the other columns.

**Table D14.** Windows on Which a Regression Did Not Converge.

| Series | Weeks | Regression, OLS, read | Regression, Prais–Winsten, read | Regression, REML, read | Regression, REML, end value kept, read | Regression, OLS, all | Regression, Prais–Winsten, all | Regression, REML, all | Regression, REML, end value kept, all |
|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Simulated, r = 0 | 12+8 | 0.0 | 0.0 | 0.9 | 0.0 | 0.0 | 0.0 | 1.1 | 0.0 |
| Simulated, r = .2 | 26+12 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Simulated, r = .2 | 12+8 | 0.0 | 0.0 | 2.0 | 0.0 | 0.0 | 0.0 | 3.0 | 0.0 |
| Simulated, r = .5 | 26+12 | 0.0 | 0.0 | 0.1 | 0.0 | 0.0 | 0.0 | 0.6 | 0.0 |
| Simulated, r = .5 | 12+8 | 0.0 | 0.0 | 5.7 | 0.0 | 0.0 | 0.0 | 10.9 | 0.0 |
| Simulated, r = .8 | 26+12 | 0.0 | 0.0 | 0.9 | 0.0 | 0.0 | 0.0 | 13.5 | 0.0 |
| Simulated, r = .8 | 12+8 | 0.0 | 0.0 | 14.7 | 0.0 | 0.0 | 0.0 | 28.7 | 0.0 |
| City requests | 26+12 | 0.0 | 0.0 | 1.4 | 0.0 | 0.0 | 0.0 | 3.1 | 0.0 |
| City requests | 12+8 | 0.0 | 0.0 | 5.9 | 0.0 | 0.0 | 0.0 | 9.4 | 0.0 |
| Product sales | 26+12 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Product sales | 12+8 | 0.0 | 0.0 | 1.6 | 0.0 | 0.0 | 0.0 | 2.2 | 0.0 |

*Notes*: Percentage of windows, nothing changed. Such a window counts as no claim.

**Table D15.** Each Reading Set to Claim a Change in 5% of Series With Nothing Changed, and at Its Own Setting: the Smallest Step Read as Better in 80% and in 50% of Windows.

| Series | Weeks | Reading | Setting | What is moved | Value | Level of the test | Claims at step 0 | Mark | 80% step | 50% step |
|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | Two-line rule | matched | margin | -0.0339 |  | 5.2 |  | 1.418 | 0.936 |
| Simulated, r = 0 | 26+12 | Two-line rule | own |  | 0.2500 |  | 0.9 |  | 1.697 | 1.215 |
| Simulated, r = 0 | 26+12 | Chart, limits | matched | multiple of the mean moving range | 2.8830 |  | 5.2 |  | 2.346 | 1.648 |
| Simulated, r = 0 | 26+12 | Chart, limits | own |  | 2.6600 |  | 8.5 |  | 2.066 | 1.399 |
| Simulated, r = 0 | 26+12 | Cusum | matched | h | 5.2290 |  | 5.5 |  | 1.196 | 0.836 |
| Simulated, r = 0 | 26+12 | Cusum, h = 4 | own |  | 4.0000 |  | 12.5 |  | 1.041 | 0.679 |
| Simulated, r = 0 | 26+12 | Cusum, h = 5 | own |  | 5.0000 |  | 6.3 |  | 1.173 | 0.811 |
| Simulated, r = 0 | 26+12 | Weighted, λ = 0.2 | matched | L | 3.0849 |  | 5.2 |  | 1.236 | 0.863 |
| Simulated, r = 0 | 26+12 | Weighted, λ = 0.2 | own |  | 3.0000 |  | 6.1 |  | 1.206 | 0.832 |
| Simulated, r = 0 | 26+12 | Weighted, λ = 0.3 | matched | L | 3.1792 |  | 5.4 |  | 1.354 | 0.940 |
| Simulated, r = 0 | 26+12 | Weighted, λ = 0.3 | own |  | 3.0000 |  | 7.5 |  | 1.254 | 0.858 |
| Simulated, r = 0 | 26+12 | Regression, OLS | matched | level of the test | 2.0360 | 0.0496 | 4.9 |  | 1.973 | 1.379 |
| Simulated, r = 0 | 26+12 | Regression, OLS | own |  | 2.0322 | 0.0500 | 5.0 |  | 1.971 | 1.376 |
| Simulated, r = 0 | 26+12 | Regression, REML | matched | level of the test | 2.1548 | 0.0384 | 5.0 |  | 2.080 | 1.447 |
| Simulated, r = 0 | 26+12 | Regression, REML | own |  | 2.0322 | 0.0500 | 6.3 |  | 1.984 | 1.368 |
| Simulated, r = 0 | 26+12 | Regression, REML, end value kept | matched | level of the test | 2.1548 | 0.0384 | 5.0 |  | 2.080 | 1.447 |
| Simulated, r = 0 | 26+12 | Regression, REML, end value kept | own |  | 2.0322 | 0.0500 | 6.3 |  | 1.984 | 1.368 |
| Simulated, r = 0 | 26+12 | Chart, limits and run | own |  |  |  | 11.8 |  | 1.392 | 0.898 |
| Simulated, r = 0 | 26+12 | Run alone | own |  |  |  | 3.7 |  | 1.702 | 1.140 |
| Simulated, r = 0 | 26+12 | Run-chart rules | own |  |  |  | 6.2 |  | 1.718 | 1.146 |
| Simulated, r = 0 | 12+8 | Two-line rule | matched | margin | 0.1141 |  | 5.0 |  | 1.931 | 1.241 |
| Simulated, r = 0 | 12+8 | Two-line rule | own |  | 0.2500 |  | 3.0 |  | 2.066 | 1.376 |
| Simulated, r = 0 | 12+8 | Chart, limits | matched | multiple of the mean moving range | 3.1212 |  | 5.3 |  | over 3 | 2.093 |
| Simulated, r = 0 | 12+8 | Chart, limits | own |  | 2.6600 |  | 11.2 |  | 2.475 | 1.584 |
| Simulated, r = 0 | 12+8 | Cusum | matched | h | 5.6075 |  | 5.7 |  | 1.646 | 1.140 |
| Simulated, r = 0 | 12+8 | Cusum, h = 4 | own |  | 4.0000 |  | 13.3 |  | 1.381 | 0.884 |
| Simulated, r = 0 | 12+8 | Cusum, h = 5 | own |  | 5.0000 |  | 7.8 |  | 1.550 | 1.047 |
| Simulated, r = 0 | 12+8 | Weighted, λ = 0.2 | matched | L | 3.2761 |  | 5.6 |  | 1.697 | 1.166 |
| Simulated, r = 0 | 12+8 | Weighted, λ = 0.2 | own |  | 3.0000 |  | 7.9 |  | 1.563 | 1.049 |
| Simulated, r = 0 | 12+8 | Weighted, λ = 0.3 | matched | L | 3.4378 |  | 5.7 |  | 1.839 | 1.265 |
| Simulated, r = 0 | 12+8 | Weighted, λ = 0.3 | own |  | 3.0000 |  | 9.6 |  | 1.596 | 1.051 |
| Simulated, r = 0 | 12+8 | Regression, OLS | matched | level of the test | 2.1098 | 0.0510 | 5.2 |  | 2.675 | 1.861 |
| Simulated, r = 0 | 12+8 | Regression, OLS | own |  | 2.1199 | 0.0500 | 5.1 |  | 2.686 | 1.869 |
| Simulated, r = 0 | 12+8 | Regression, REML | matched | level of the test | 2.4227 | 0.0276 | 5.2 |  | over 3 | 2.070 |
| Simulated, r = 0 | 12+8 | Regression, REML | own |  | 2.1199 | 0.0500 | 8.2 |  | 2.738 | 1.815 |
| Simulated, r = 0 | 12+8 | Regression, REML, end value kept | matched | level of the test | 2.4477 | 0.0263 | 5.2 |  | over 3 | 2.081 |
| Simulated, r = 0 | 12+8 | Regression, REML, end value kept | own |  | 2.1199 | 0.0500 | 8.4 |  | 2.720 | 1.804 |
| Simulated, r = 0 | 12+8 | Chart, limits and run | own |  |  |  | 13.0 |  | 1.641 | 1.066 |
| Simulated, r = 0 | 12+8 | Run alone | own |  |  |  | 2.2 |  | 1.984 | 1.396 |
| Simulated, r = 0 | 12+8 | Run-chart rules | own |  |  |  | 5.9 |  | 1.935 | 1.302 |
| Simulated, r = .2 | 26+12 | Two-line rule | matched | margin | 0.0785 |  | 4.8 |  | 1.599 | 1.061 |
| Simulated, r = .2 | 26+12 | Two-line rule | own |  | 0.2500 |  | 2.3 |  | 1.762 | 1.226 |
| Simulated, r = .2 | 26+12 | Chart, limits | matched | multiple of the mean moving range | 3.1503 |  | 4.8 |  | 2.357 | 1.658 |
| Simulated, r = .2 | 26+12 | Chart, limits | own |  | 2.6600 |  | 13.9 |  | 1.808 | 1.160 |
| Simulated, r = .2 | 26+12 | Cusum | matched | h | 7.5827 |  | 4.8 |  | 1.364 | 0.952 |
| Simulated, r = .2 | 26+12 | Cusum, h = 4 | own |  | 4.0000 |  | 28.0 |  | 0.958 | 0.542 |
| Simulated, r = .2 | 26+12 | Cusum, h = 5 | own |  | 5.0000 |  | 17.0 |  | 1.095 | 0.677 |
| Simulated, r = .2 | 26+12 | Weighted, λ = 0.2 | matched | L | 3.8678 |  | 4.9 |  | 1.440 | 1.005 |
| Simulated, r = .2 | 26+12 | Weighted, λ = 0.2 | own |  | 3.0000 |  | 16.2 |  | 1.119 | 0.691 |
| Simulated, r = .2 | 26+12 | Weighted, λ = 0.3 | matched | L | 3.9388 |  | 4.7 |  | 1.559 | 1.091 |
| Simulated, r = .2 | 26+12 | Weighted, λ = 0.3 | own |  | 3.0000 |  | 18.6 |  | 1.141 | 0.696 |
| Simulated, r = .2 | 26+12 | Regression, OLS | matched | level of the test | 2.4241 | 0.0208 | 5.0 |  | 2.250 | 1.573 |
| Simulated, r = .2 | 26+12 | Regression, OLS | own |  | 2.0322 | 0.0500 | 10.3 |  | 1.992 | 1.318 |
| Simulated, r = .2 | 26+12 | Regression, REML | matched | level of the test | 2.2535 | 0.0308 | 5.0 |  | 2.357 | 1.648 |
| Simulated, r = .2 | 26+12 | Regression, REML | own |  | 2.0322 | 0.0500 | 7.6 |  | 2.184 | 1.485 |
| Simulated, r = .2 | 26+12 | Regression, REML, end value kept | matched | level of the test | 2.2537 | 0.0308 | 5.0 |  | 2.357 | 1.649 |
| Simulated, r = .2 | 26+12 | Regression, REML, end value kept | own |  | 2.0322 | 0.0500 | 7.6 |  | 2.184 | 1.485 |
| Simulated, r = .2 | 26+12 | Chart, limits and run | own |  |  |  | 19.8 |  | 1.298 | 0.784 |
| Simulated, r = .2 | 26+12 | Run alone | own |  |  |  | 7.5 |  | 1.679 | 1.087 |
| Simulated, r = .2 | 26+12 | Run-chart rules | own |  |  |  | 15.2 |  | 1.625 | 1.003 |
| Simulated, r = .2 | 12+8 | Two-line rule | matched | margin | 0.2636 |  | 4.8 |  | 2.156 | 1.397 |
| Simulated, r = .2 | 12+8 | Two-line rule | own |  | 0.2500 |  | 5.0 |  | 2.144 | 1.383 |
| Simulated, r = .2 | 12+8 | Chart, limits | matched | multiple of the mean moving range | 3.4434 |  | 5.0 |  | over 3 | 2.135 |
| Simulated, r = .2 | 12+8 | Chart, limits | own |  | 2.6600 |  | 16.0 |  | 2.177 | 1.347 |
| Simulated, r = .2 | 12+8 | Cusum | matched | h | 7.7643 |  | 4.9 |  | 1.853 | 1.297 |
| Simulated, r = .2 | 12+8 | Cusum, h = 4 | own |  | 4.0000 |  | 24.6 |  | 1.295 | 0.758 |
| Simulated, r = .2 | 12+8 | Cusum, h = 5 | own |  | 5.0000 |  | 15.8 |  | 1.453 | 0.920 |
| Simulated, r = .2 | 12+8 | Weighted, λ = 0.2 | matched | L | 4.0902 |  | 5.0 |  | 1.939 | 1.347 |
| Simulated, r = .2 | 12+8 | Weighted, λ = 0.2 | own |  | 3.0000 |  | 16.0 |  | 1.461 | 0.913 |
| Simulated, r = .2 | 12+8 | Weighted, λ = 0.3 | matched | L | 4.2368 |  | 4.8 |  | 2.079 | 1.444 |
| Simulated, r = .2 | 12+8 | Weighted, λ = 0.3 | own |  | 3.0000 |  | 18.6 |  | 1.470 | 0.898 |
| Simulated, r = .2 | 12+8 | Regression, OLS | matched | level of the test | 2.4888 | 0.0242 | 4.8 |  | 2.973 | 2.075 |
| Simulated, r = .2 | 12+8 | Regression, OLS | own |  | 2.1199 | 0.0500 | 9.0 |  | 2.652 | 1.769 |
| Simulated, r = .2 | 12+8 | Regression, REML | matched | level of the test | 2.5759 | 0.0203 | 5.0 |  | over 3 | 2.343 |
| Simulated, r = .2 | 12+8 | Regression, REML | own |  | 2.1199 | 0.0500 | 9.3 |  | 2.942 | 1.934 |
| Simulated, r = .2 | 12+8 | Regression, REML, end value kept | matched | level of the test | 2.5952 | 0.0195 | 5.0 |  | over 3 | 2.334 |
| Simulated, r = .2 | 12+8 | Regression, REML, end value kept | own |  | 2.1199 | 0.0500 | 9.7 |  | 2.889 | 1.907 |
| Simulated, r = .2 | 12+8 | Chart, limits and run | own |  |  |  | 19.3 |  | 1.571 | 0.973 |
| Simulated, r = .2 | 12+8 | Run alone | own |  |  |  | 4.6 |  | 1.982 | 1.353 |
| Simulated, r = .2 | 12+8 | Run-chart rules | own |  |  |  | 11.4 |  | 1.905 | 1.223 |
| Simulated, r = .5 | 26+12 | Two-line rule | matched | margin | 0.3873 |  | 5.0 |  | 2.040 | 1.351 |
| Simulated, r = .5 | 26+12 | Two-line rule | own |  | 0.2500 |  | 7.3 |  | 1.922 | 1.229 |
| Simulated, r = .5 | 26+12 | Chart, limits | matched | multiple of the mean moving range | 3.8688 |  | 5.2 |  | 2.487 | 1.756 |
| Simulated, r = .5 | 26+12 | Chart, limits | own |  | 2.6600 |  | 32.8 |  | 1.428 | 0.765 |
| Simulated, r = .5 | 26+12 | Cusum | matched | h | 14.5166 |  | 4.9 |  | 1.730 | 1.224 |
| Simulated, r = .5 | 26+12 | Cusum, h = 4 | own |  | 4.0000 |  | 61.6 |  | 0.832 | 0.291 |
| Simulated, r = .5 | 26+12 | Cusum, h = 5 | own |  | 5.0000 |  | 49.4 |  | 0.959 | 0.428 |
| Simulated, r = .5 | 26+12 | Weighted, λ = 0.2 | matched | L | 5.9187 |  | 5.1 |  | 1.870 | 1.318 |
| Simulated, r = .5 | 26+12 | Weighted, λ = 0.2 | own |  | 3.0000 |  | 47.6 |  | 0.976 | 0.450 |
| Simulated, r = .5 | 26+12 | Weighted, λ = 0.3 | matched | L | 5.8403 |  | 5.0 |  | 1.978 | 1.394 |
| Simulated, r = .5 | 26+12 | Weighted, λ = 0.3 | own |  | 3.0000 |  | 50.6 |  | 0.966 | 0.427 |
| Simulated, r = .5 | 26+12 | Regression, OLS | matched | level of the test | 3.4036 | 0.0017 | 4.9 |  | 2.785 | 1.929 |
| Simulated, r = .5 | 26+12 | Regression, OLS | own |  | 2.0322 | 0.0500 | 23.8 |  | 1.987 | 1.157 |
| Simulated, r = .5 | 26+12 | Regression, REML | matched | level of the test | 2.6319 | 0.0127 | 5.1 |  | 2.668 | 1.875 |
| Simulated, r = .5 | 26+12 | Regression, REML | own |  | 2.0322 | 0.0500 | 11.9 |  | 2.217 | 1.445 |
| Simulated, r = .5 | 26+12 | Regression, REML, end value kept | matched | level of the test | 2.6319 | 0.0127 | 5.1 |  | 2.667 | 1.874 |
| Simulated, r = .5 | 26+12 | Regression, REML, end value kept | own |  | 2.0322 | 0.0500 | 11.9 |  | 2.216 | 1.444 |
| Simulated, r = .5 | 26+12 | Chart, limits and run | own |  |  |  | 43.2 |  | 1.134 | 0.539 |
| Simulated, r = .5 | 26+12 | Run alone | own |  |  |  | 20.6 |  | 1.621 | 0.949 |
| Simulated, r = .5 | 26+12 | Run-chart rules | own |  |  |  | 42.2 |  | 1.376 | 0.647 |
| Simulated, r = .5 | 12+8 | Two-line rule | matched | margin | 0.6485 |  | 4.9 |  | 2.629 | 1.691 |
| Simulated, r = .5 | 12+8 | Two-line rule | own |  | 0.2500 |  | 11.7 |  | 2.278 | 1.359 |
| Simulated, r = .5 | 12+8 | Chart, limits | matched | multiple of the mean moving range | 4.2445 |  | 4.9 |  | over 3 | 2.209 |
| Simulated, r = .5 | 12+8 | Chart, limits | own |  | 2.6600 |  | 31.8 |  | 1.763 | 0.936 |
| Simulated, r = .5 | 12+8 | Cusum | matched | h | 13.6066 |  | 5.1 |  | 2.257 | 1.566 |
| Simulated, r = .5 | 12+8 | Cusum, h = 4 | own |  | 4.0000 |  | 51.2 |  | 1.170 | 0.496 |
| Simulated, r = .5 | 12+8 | Cusum, h = 5 | own |  | 5.0000 |  | 40.9 |  | 1.317 | 0.644 |
| Simulated, r = .5 | 12+8 | Weighted, λ = 0.2 | matched | L | 6.1797 |  | 4.9 |  | 2.405 | 1.657 |
| Simulated, r = .5 | 12+8 | Weighted, λ = 0.2 | own |  | 3.0000 |  | 40.4 |  | 1.310 | 0.642 |
| Simulated, r = .5 | 12+8 | Weighted, λ = 0.3 | matched | L | 6.2126 |  | 4.8 |  | 2.521 | 1.739 |
| Simulated, r = .5 | 12+8 | Weighted, λ = 0.3 | own |  | 3.0000 |  | 43.6 |  | 1.289 | 0.609 |
| Simulated, r = .5 | 12+8 | Regression, OLS | matched | level of the test | 3.2368 | 0.0052 | 5.1 |  | over 3 | 2.249 |
| Simulated, r = .5 | 12+8 | Regression, OLS | own |  | 2.1199 | 0.0500 | 18.4 |  | 2.432 | 1.460 |
| Simulated, r = .5 | 12+8 | Regression, REML | matched | level of the test | 2.8429 | 0.0118 | 4.8 |  | over 3 | 2.428 |
| Simulated, r = .5 | 12+8 | Regression, REML | own |  | 2.1199 | 0.0500 | 11.0 |  | 2.902 | 1.828 |
| Simulated, r = .5 | 12+8 | Regression, REML, end value kept | matched | level of the test | 2.8561 | 0.0114 | 4.8 |  | over 3 | 2.372 |
| Simulated, r = .5 | 12+8 | Regression, REML, end value kept | own |  | 2.1199 | 0.0500 | 11.5 |  | 2.696 | 1.761 |
| Simulated, r = .5 | 12+8 | Chart, limits and run | own |  |  |  | 38.2 |  | 1.423 | 0.712 |
| Simulated, r = .5 | 12+8 | Run alone | own |  |  |  | 13.1 |  | 1.930 | 1.203 |
| Simulated, r = .5 | 12+8 | Run-chart rules | own |  |  |  | 29.1 |  | 1.782 | 0.970 |

*Notes*: Steps in standard deviations, by a straight line between neighbouring steps of 0.25. Settings found on 40,000 series and read on 20,000 others, on the windows the two-line rule reads. Mark: the rate at step 0 on the second set is outside 4% to 6%. The curves are in `declared_b3.csv`.

**Table D16.** Within a Case, Which Reading Finds Smaller Steps Than Which, at Equal False-Claim Rates.

| Series | Weeks | Reading | 80% step | Finds smaller steps than | Cannot be settled |
|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | Two-line rule | 1.418 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = 0 | 26+12 | Chart, limits | 2.346 | none |  |
| Simulated, r = 0 | 26+12 | Cusum | 1.196 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = 0 | 26+12 | Weighted, λ = 0.2 | 1.236 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = 0 | 26+12 | Weighted, λ = 0.3 | 1.354 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = 0 | 26+12 | Regression, OLS | 1.973 | Chart, limits |  |
| Simulated, r = 0 | 26+12 | Regression, REML | 2.080 | Chart, limits |  |
| Simulated, r = 0 | 26+12 | Regression, REML, end value kept | 2.080 | Chart, limits |  |
| Simulated, r = 0 | 12+8 | Two-line rule | 1.931 | Regression, OLS; Chart, limits; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = 0 | 12+8 | Chart, limits | over 3 | none |  |
| Simulated, r = 0 | 12+8 | Cusum | 1.646 | Two-line rule; Regression, OLS; Chart, limits; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = 0 | 12+8 | Weighted, λ = 0.2 | 1.697 | Regression, OLS; Chart, limits; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = 0 | 12+8 | Weighted, λ = 0.3 | 1.839 | Regression, OLS; Chart, limits; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = 0 | 12+8 | Regression, OLS | 2.675 | Chart, limits; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = 0 | 12+8 | Regression, REML | over 3 | none |  |
| Simulated, r = 0 | 12+8 | Regression, REML, end value kept | over 3 | none |  |
| Simulated, r = .2 | 26+12 | Two-line rule | 1.599 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .2 | 26+12 | Chart, limits | 2.357 | none |  |
| Simulated, r = .2 | 26+12 | Cusum | 1.364 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .2 | 26+12 | Weighted, λ = 0.2 | 1.440 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .2 | 26+12 | Weighted, λ = 0.3 | 1.559 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .2 | 26+12 | Regression, OLS | 2.250 | none |  |
| Simulated, r = .2 | 26+12 | Regression, REML | 2.357 | none |  |
| Simulated, r = .2 | 26+12 | Regression, REML, end value kept | 2.357 | none |  |
| Simulated, r = .2 | 12+8 | Two-line rule | 2.156 | Regression, OLS; Chart, limits; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .2 | 12+8 | Chart, limits | over 3 | none |  |
| Simulated, r = .2 | 12+8 | Cusum | 1.853 | Two-line rule; Regression, OLS; Chart, limits; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .2 | 12+8 | Weighted, λ = 0.2 | 1.939 | Regression, OLS; Chart, limits; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .2 | 12+8 | Weighted, λ = 0.3 | 2.079 | Regression, OLS; Chart, limits; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .2 | 12+8 | Regression, OLS | 2.973 | none | Chart, limits; Regression, REML; Regression, REML, end value kept |
| Simulated, r = .2 | 12+8 | Regression, REML | over 3 | none |  |
| Simulated, r = .2 | 12+8 | Regression, REML, end value kept | over 3 | none |  |
| Simulated, r = .5 | 26+12 | Two-line rule | 2.040 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .5 | 26+12 | Chart, limits | 2.487 | Regression, OLS |  |
| Simulated, r = .5 | 26+12 | Cusum | 1.730 | Two-line rule; Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .5 | 26+12 | Weighted, λ = 0.2 | 1.870 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .5 | 26+12 | Weighted, λ = 0.3 | 1.978 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .5 | 26+12 | Regression, OLS | 2.785 | none |  |
| Simulated, r = .5 | 26+12 | Regression, REML | 2.668 | none |  |
| Simulated, r = .5 | 26+12 | Regression, REML, end value kept | 2.667 | none |  |
| Simulated, r = .5 | 12+8 | Two-line rule | 2.629 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .5 | 12+8 | Chart, limits | over 3 | none |  |
| Simulated, r = .5 | 12+8 | Cusum | 2.257 | Two-line rule; Weighted, λ = 0.3; Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .5 | 12+8 | Weighted, λ = 0.2 | 2.405 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .5 | 12+8 | Weighted, λ = 0.3 | 2.521 | Chart, limits; Regression, OLS; Regression, REML; Regression, REML, end value kept |  |
| Simulated, r = .5 | 12+8 | Regression, OLS | over 3 | none |  |
| Simulated, r = .5 | 12+8 | Regression, REML | over 3 | none |  |
| Simulated, r = .5 | 12+8 | Regression, REML, end value kept | over 3 | none |  |

*Notes*: A reading finds smaller steps than another only where its 80% step is lower by more than 0.25; every pair not listed is not separated. A step of 2.75 or more against one over 3 cannot be settled. No ranking across cases.

**Table D17.** A Late Step and a Fading Change Beside a Step, Windows the Two-Line Rule Reads: Charts.

| Series | Weeks | Change | Two-line rule | Chart, limits | Chart, limits and run | Run alone | Run-chart rules | Cusum, h = 4 | Cusum, h = 5 | Weighted, λ = 0.2 | Weighted, λ = 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | no change | 1.0 | 8.4 | **11.7** | 3.7 | 6.0 | **12.0** | 5.9 | 5.8 | 7.1 |
| Simulated, r = 0 | 26+12 | step | 70.6 | 55.6 | 86.0 | 71.8 | 70.7 | 97.5 | 95.2 | 93.9 | 91.3 |
| Simulated, r = 0 | 26+12 | late step | 22.0 | 45.4 | 76.6 | 60.8 | 38.7 | 91.2 | 84.4 | 81.1 | 80.2 |
| Simulated, r = 0 | 26+12 | fading change | 11.8 | 25.7 | 39.7 | 20.4 | 23.3 | 58.4 | 45.2 | 42.0 | 42.2 |
| Simulated, r = 0 | 12+8 | no change | 3.0 | **10.5** | **12.4** | 2.2 | 5.8 | **12.6** | 7.1 | 7.5 | 9.2 |
| Simulated, r = 0 | 12+8 | step | 57.0 | 47.0 | 74.2 | 55.9 | 60.2 | 86.0 | 78.1 | 77.3 | 76.0 |
| Simulated, r = 0 | 12+8 | late step | 10.3 | 33.5 | 37.1 | 6.7 | 10.2 | 56.9 | 43.6 | 42.8 | 47.4 |
| Simulated, r = 0 | 12+8 | fading change | 20.9 | 28.4 | 40.0 | 18.3 | 27.0 | 52.6 | 40.8 | 40.1 | 41.4 |
| Simulated, r = .2 | 26+12 | no change | 2.2 | **13.3** | **19.8** | 8.0 | **15.7** | **27.3** | **16.7** | **15.9** | **18.1** |
| Simulated, r = .2 | 26+12 | step | 67.9 | 67.1 | 88.5 | 73.3 | 76.1 | 97.6 | 95.8 | 95.2 | 94.1 |
| Simulated, r = .2 | 26+12 | late step | 23.0 | 56.0 | 79.8 | 63.1 | 48.9 | 92.2 | 87.2 | 84.7 | 84.8 |
| Simulated, r = .2 | 26+12 | fading change | 14.3 | 34.3 | 47.7 | 24.4 | 33.1 | 67.2 | 55.6 | 53.7 | 54.4 |
| Simulated, r = .2 | 12+8 | no change | 5.1 | **16.0** | **19.1** | 4.3 | **11.2** | **24.6** | **15.9** | **16.1** | **18.8** |
| Simulated, r = .2 | 12+8 | step | 55.6 | 55.8 | 76.9 | 57.4 | 62.9 | 88.0 | 82.3 | 82.1 | 81.5 |
| Simulated, r = .2 | 12+8 | late step | 12.2 | 41.0 | 45.1 | 9.2 | 15.2 | 64.8 | 53.5 | 51.1 | 55.8 |
| Simulated, r = .2 | 12+8 | fading change | 22.9 | 35.3 | 46.6 | 21.9 | 32.6 | 60.6 | 50.1 | 49.6 | 51.1 |

*Notes*: Lines "no change": percentage of windows with a claim in either direction (bold: above 10%). Other lines: percentage read as better, each reading at its own false-claim rate.

**Table D18.** A Late Step and a Fading Change Beside a Step, Windows the Two-Line Rule Reads: Regressions.

| Series | Weeks | Change | Regression, OLS | Regression, Prais–Winsten | Regression, REML | Regression, REML, end value kept |
|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | no change | 5.1 | 8.3 | 6.3 | 6.3 |
| Simulated, r = 0 | 26+12 | step | 57.7 | 64.0 | 57.9 | 57.9 |
| Simulated, r = 0 | 26+12 | late step | 2.9 | 4.1 | 3.2 | 3.2 |
| Simulated, r = 0 | 26+12 | fading change | 46.1 | 52.4 | 47.0 | 47.0 |
| Simulated, r = 0 | 12+8 | no change | 4.9 | **11.1** | 8.3 | 8.6 |
| Simulated, r = 0 | 12+8 | step | 35.4 | 47.3 | 38.5 | 38.9 |
| Simulated, r = 0 | 12+8 | late step | 1.1 | 2.5 | 2.0 | 2.1 |
| Simulated, r = 0 | 12+8 | fading change | 31.6 | 42.9 | 35.1 | 35.6 |
| Simulated, r = .2 | 26+12 | no change | 9.9 | **10.2** | 7.6 | 7.6 |
| Simulated, r = .2 | 26+12 | step | 59.0 | 57.7 | 51.0 | 51.0 |
| Simulated, r = .2 | 26+12 | late step | 5.5 | 5.4 | 4.0 | 4.0 |
| Simulated, r = .2 | 26+12 | fading change | 48.9 | 48.1 | 42.2 | 42.2 |
| Simulated, r = .2 | 12+8 | no change | 8.9 | **13.6** | 9.2 | 9.6 |
| Simulated, r = .2 | 12+8 | step | 39.6 | 44.6 | 35.1 | 35.7 |
| Simulated, r = .2 | 12+8 | late step | 2.4 | 3.5 | 2.5 | 2.7 |
| Simulated, r = .2 | 12+8 | fading change | 36.2 | 41.0 | 32.4 | 33.1 |

*Notes*: Lines "no change": percentage of windows with a claim in either direction (bold: above 10%). Other lines: percentage read as better, each reading at its own false-claim rate.

**Table D19.** A Late Step and a Fading Change Beside a Step, All Windows: Charts.

| Series | Weeks | Change | Two-line rule | Chart, limits | Chart, limits and run | Run alone | Run-chart rules | Cusum, h = 4 | Cusum, h = 5 | Weighted, λ = 0.2 | Weighted, λ = 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | no change | 1.0 | 8.9 | **12.1** | 3.7 | 6.4 | **12.4** | 6.2 | 6.1 | 7.4 |
| Simulated, r = 0 | 26+12 | step | 69.2 | 56.2 | 86.2 | 71.8 | 71.0 | 97.5 | 95.3 | 94.0 | 91.5 |
| Simulated, r = 0 | 26+12 | late step | 21.6 | 46.1 | 76.8 | 60.8 | 39.3 | 91.4 | 84.6 | 81.3 | 80.4 |
| Simulated, r = 0 | 26+12 | fading change | 11.6 | 26.2 | 40.1 | 20.3 | 23.8 | 58.8 | 45.6 | 42.5 | 42.7 |
| Simulated, r = 0 | 12+8 | no change | 2.9 | **11.3** | **13.2** | 2.2 | 6.1 | **13.4** | 7.6 | 8.0 | 9.8 |
| Simulated, r = 0 | 12+8 | step | 55.3 | 48.0 | 74.6 | 55.9 | 60.4 | 86.4 | 78.6 | 77.8 | 76.6 |
| Simulated, r = 0 | 12+8 | late step | 10.0 | 34.4 | 38.0 | 6.7 | 10.7 | 57.5 | 44.4 | 43.6 | 48.1 |
| Simulated, r = 0 | 12+8 | fading change | 20.3 | 29.4 | 40.8 | 18.3 | 27.3 | 53.4 | 41.7 | 41.0 | 42.3 |
| Simulated, r = .2 | 26+12 | no change | 2.0 | **15.3** | **21.5** | 8.0 | **18.7** | **29.3** | **18.3** | **17.4** | **19.9** |
| Simulated, r = .2 | 26+12 | step | 59.5 | 69.2 | 89.0 | 73.1 | 77.6 | 97.7 | 96.1 | 95.4 | 94.5 |
| Simulated, r = .2 | 26+12 | late step | 20.1 | 58.3 | 80.5 | 62.9 | 51.9 | 92.7 | 87.8 | 85.5 | 85.6 |
| Simulated, r = .2 | 26+12 | fading change | 12.6 | 36.6 | 49.4 | 24.2 | 35.9 | 68.3 | 57.1 | 55.4 | 56.0 |
| Simulated, r = .2 | 12+8 | no change | 4.7 | **17.3** | **20.4** | 4.4 | **12.3** | **26.1** | **17.0** | **17.2** | **20.1** |
| Simulated, r = .2 | 12+8 | step | 51.1 | 57.7 | 77.7 | 57.4 | 63.7 | 88.5 | 83.0 | 82.8 | 82.3 |
| Simulated, r = .2 | 12+8 | late step | 11.3 | 42.9 | 46.9 | 9.4 | 16.5 | 65.9 | 54.8 | 52.2 | 56.9 |
| Simulated, r = .2 | 12+8 | fading change | 21.1 | 37.2 | 47.9 | 22.0 | 33.6 | 61.9 | 51.5 | 51.1 | 52.6 |

*Notes*: Lines "no change": percentage of windows with a claim in either direction (bold: above 10%). Other lines: percentage read as better, each reading at its own false-claim rate.

**Table D20.** A Late Step and a Fading Change Beside a Step, All Windows: Regressions.

| Series | Weeks | Change | Regression, OLS | Regression, Prais–Winsten | Regression, REML | Regression, REML, end value kept |
|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | no change | 5.1 | 8.2 | 6.3 | 6.3 |
| Simulated, r = 0 | 26+12 | step | 57.7 | 63.6 | 57.5 | 57.5 |
| Simulated, r = 0 | 26+12 | late step | 2.9 | 4.1 | 3.2 | 3.2 |
| Simulated, r = 0 | 26+12 | fading change | 46.1 | 52.0 | 46.7 | 46.7 |
| Simulated, r = 0 | 12+8 | no change | 4.9 | **10.9** | 8.2 | 8.6 |
| Simulated, r = 0 | 12+8 | step | 35.4 | 46.9 | 38.1 | 38.5 |
| Simulated, r = 0 | 12+8 | late step | 1.1 | 2.5 | 2.0 | 2.1 |
| Simulated, r = 0 | 12+8 | fading change | 31.6 | 42.5 | 34.7 | 35.2 |
| Simulated, r = .2 | 26+12 | no change | 9.7 | 9.4 | 7.1 | 7.1 |
| Simulated, r = .2 | 26+12 | step | 58.6 | 55.9 | 49.1 | 49.1 |
| Simulated, r = .2 | 26+12 | late step | 5.5 | 5.0 | 3.7 | 3.7 |
| Simulated, r = .2 | 26+12 | fading change | 48.6 | 46.5 | 40.7 | 40.7 |
| Simulated, r = .2 | 12+8 | no change | 8.8 | **13.0** | 8.8 | 9.4 |
| Simulated, r = .2 | 12+8 | step | 39.4 | 43.6 | 34.2 | 35.1 |
| Simulated, r = .2 | 12+8 | late step | 2.3 | 3.4 | 2.4 | 2.7 |
| Simulated, r = .2 | 12+8 | fading change | 36.0 | 40.0 | 31.5 | 32.6 |

*Notes*: Lines "no change": percentage of windows with a claim in either direction (bold: above 10%). Other lines: percentage read as better, each reading at its own false-claim rate.

**Table D21.** A Yearly Season, Windows the Two-Line Rule Reads: Charts.

| Series | Height | Weeks | Change | Two-line rule | Chart, limits | Chart, limits and run | Run alone | Run-chart rules | Cusum, h = 4 | Cusum, h = 5 | Weighted, λ = 0.2 | Weighted, λ = 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 0.5 | 26+12 | no change | 4.6 | **14.2** | **25.3** | **13.8** | **19.4** | **34.4** | **24.3** | **23.8** | **23.9** |
| Simulated, r = 0 | 0.5 | 26+12 | step | 54.7 | 54.5 | 77.4 | 65.3 | 66.7 | 88.6 | 83.8 | 82.4 | 80.5 |
| Simulated, r = 0 | 0.5 | 12+8 | no change | 4.8 | **13.3** | **17.5** | 5.3 | **10.2** | **20.8** | **13.5** | **13.8** | **15.4** |
| Simulated, r = 0 | 0.5 | 12+8 | step | 53.4 | 47.2 | 71.4 | 55.2 | 59.2 | 81.5 | 74.1 | 73.7 | 72.7 |
| Simulated, r = 0 | 1.0 | 26+12 | no change | **15.0** | **32.6** | **55.6** | **40.8** | **55.0** | **70.0** | **61.6** | **60.3** | **59.3** |
| Simulated, r = 0 | 1.0 | 26+12 | step | 39.5 | 54.6 | 66.4 | 58.4 | 64.0 | 72.6 | 68.6 | 68.1 | 67.8 |
| Simulated, r = 0 | 1.0 | 12+8 | no change | 9.0 | **21.8** | **31.8** | **15.3** | **23.5** | **40.3** | **30.9** | **32.0** | **33.1** |
| Simulated, r = 0 | 1.0 | 12+8 | step | 45.3 | 48.2 | 65.1 | 52.1 | 55.9 | 72.5 | 66.8 | 66.5 | 66.6 |
| Simulated, r = .2 | 0.5 | 26+12 | no change | 6.9 | **22.1** | **34.9** | **19.4** | **31.4** | **49.1** | **37.4** | **36.6** | **37.7** |
| Simulated, r = .2 | 0.5 | 26+12 | step | 55.2 | 64.5 | 81.2 | 67.3 | 72.5 | 91.0 | 87.4 | 86.7 | 86.0 |
| Simulated, r = .2 | 0.5 | 12+8 | no change | 7.2 | **19.3** | **24.6** | 8.1 | **16.2** | **32.2** | **22.9** | **23.1** | **25.4** |
| Simulated, r = .2 | 0.5 | 12+8 | step | 52.3 | 56.0 | 74.4 | 57.1 | 62.2 | 84.5 | 78.4 | 78.4 | 78.3 |
| Simulated, r = .2 | 1.0 | 26+12 | no change | **16.3** | **41.4** | **60.4** | **43.4** | **63.5** | **75.8** | **67.9** | **67.1** | **67.1** |
| Simulated, r = .2 | 1.0 | 26+12 | step | 39.8 | 60.7 | 70.0 | 60.0 | 69.4 | 77.2 | 72.9 | 72.4 | 72.3 |
| Simulated, r = .2 | 1.0 | 12+8 | no change | **11.2** | **28.2** | **38.0** | **18.0** | **28.9** | **49.5** | **39.5** | **40.2** | **41.9** |
| Simulated, r = .2 | 1.0 | 12+8 | step | 45.0 | 55.0 | 68.3 | 53.6 | 58.6 | 76.3 | 71.3 | 71.1 | 71.5 |

*Notes*: Lines "no change": percentage of windows with a claim in either direction (bold: above 10%). Other lines: percentage read as better, each reading at its own false-claim rate. The share read is in the column `read` of `declared_b5.csv`.

**Table D22.** A Yearly Season, Windows the Two-Line Rule Reads: Regressions.

| Series | Height | Weeks | Change | Regression, OLS | Regression, Prais–Winsten | Regression, REML | Regression, REML, end value kept |
|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 0.5 | 26+12 | no change | 6.8 | **10.4** | 8.1 | 8.1 |
| Simulated, r = 0 | 0.5 | 26+12 | step | 56.6 | 62.0 | 56.6 | 56.6 |
| Simulated, r = 0 | 0.5 | 12+8 | no change | 5.1 | **11.3** | 8.2 | 8.4 |
| Simulated, r = 0 | 0.5 | 12+8 | step | 35.0 | 46.3 | 38.1 | 38.4 |
| Simulated, r = 0 | 1.0 | 26+12 | no change | **11.9** | **15.6** | **12.1** | **12.1** |
| Simulated, r = 0 | 1.0 | 26+12 | step | 55.2 | 58.9 | 53.8 | 53.8 |
| Simulated, r = 0 | 1.0 | 12+8 | no change | 5.2 | **11.4** | 8.3 | 8.5 |
| Simulated, r = 0 | 1.0 | 12+8 | step | 35.8 | 47.1 | 38.4 | 38.8 |
| Simulated, r = .2 | 0.5 | 26+12 | no change | **11.7** | **11.7** | 8.6 | 8.6 |
| Simulated, r = .2 | 0.5 | 26+12 | step | 58.4 | 56.8 | 50.3 | 50.3 |
| Simulated, r = .2 | 0.5 | 12+8 | no change | 8.9 | **13.8** | 9.1 | 9.4 |
| Simulated, r = .2 | 0.5 | 12+8 | step | 40.1 | 45.2 | 35.7 | 36.5 |
| Simulated, r = .2 | 1.0 | 26+12 | no change | **16.7** | **16.2** | **11.9** | **11.9** |
| Simulated, r = .2 | 1.0 | 26+12 | step | 56.5 | 55.1 | 49.0 | 49.0 |
| Simulated, r = .2 | 1.0 | 12+8 | no change | 9.3 | **14.3** | 9.7 | 10.0 |
| Simulated, r = .2 | 1.0 | 12+8 | step | 40.2 | 45.2 | 35.8 | 36.5 |

*Notes*: Lines "no change": percentage of windows with a claim in either direction (bold: above 10%). Other lines: percentage read as better, each reading at its own false-claim rate. The share read is in the column `read` of `declared_b5.csv`.

**Table D23.** A Yearly Season, All Windows: Charts.

| Series | Height | Weeks | Change | Two-line rule | Chart, limits | Chart, limits and run | Run alone | Run-chart rules | Cusum, h = 4 | Cusum, h = 5 | Weighted, λ = 0.2 | Weighted, λ = 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 0.5 | 26+12 | no change | 4.5 | **14.9** | **25.9** | **13.8** | **20.0** | **35.0** | **24.9** | **24.4** | **24.5** |
| Simulated, r = 0 | 0.5 | 26+12 | step | 53.3 | 55.2 | 77.7 | 65.3 | 67.0 | 88.7 | 84.0 | 82.6 | 80.8 |
| Simulated, r = 0 | 0.5 | 12+8 | no change | 4.7 | **14.1** | **18.2** | 5.3 | **10.4** | **21.5** | **14.1** | **14.3** | **16.0** |
| Simulated, r = 0 | 0.5 | 12+8 | step | 51.8 | 48.2 | 71.8 | 55.0 | 59.3 | 81.8 | 74.5 | 74.2 | 73.2 |
| Simulated, r = 0 | 1.0 | 26+12 | no change | **14.3** | **34.1** | **56.5** | **41.0** | **55.7** | **70.7** | **62.6** | **61.2** | **60.3** |
| Simulated, r = 0 | 1.0 | 26+12 | step | 37.7 | 55.3 | 66.6 | 58.3 | 64.3 | 72.8 | 68.8 | 68.3 | 68.1 |
| Simulated, r = 0 | 1.0 | 12+8 | no change | 8.7 | **22.8** | **32.6** | **15.3** | **23.9** | **41.2** | **31.7** | **32.8** | **33.9** |
| Simulated, r = 0 | 1.0 | 12+8 | step | 43.8 | 49.2 | 65.6 | 52.0 | 56.0 | 73.0 | 67.3 | 67.0 | 67.1 |
| Simulated, r = .2 | 0.5 | 26+12 | no change | 6.0 | **24.5** | **36.8** | **19.3** | **34.5** | **51.0** | **39.3** | **38.4** | **39.7** |
| Simulated, r = .2 | 0.5 | 26+12 | step | 47.7 | 66.5 | 82.0 | 67.3 | 74.2 | 91.4 | 87.9 | 87.4 | 86.7 |
| Simulated, r = .2 | 0.5 | 12+8 | no change | 6.6 | **20.9** | **26.0** | 8.1 | **17.2** | **33.6** | **23.9** | **24.2** | **26.7** |
| Simulated, r = .2 | 0.5 | 12+8 | step | 48.0 | 57.5 | 75.1 | 57.0 | 62.9 | 85.0 | 79.1 | 79.1 | 79.0 |
| Simulated, r = .2 | 1.0 | 26+12 | no change | **13.4** | **45.1** | **62.8** | **44.1** | **66.3** | **77.7** | **70.0** | **69.1** | **69.2** |
| Simulated, r = .2 | 1.0 | 26+12 | step | 32.8 | 62.2 | 70.7 | 59.7 | 70.3 | 77.5 | 73.2 | 72.8 | 73.0 |
| Simulated, r = .2 | 1.0 | 12+8 | no change | **10.2** | **30.0** | **39.4** | **18.2** | **30.1** | **50.9** | **40.9** | **41.5** | **43.3** |
| Simulated, r = .2 | 1.0 | 12+8 | step | 41.3 | 56.3 | 69.0 | 53.6 | 59.1 | 76.8 | 71.8 | 71.7 | 72.1 |

*Notes*: Lines "no change": percentage of windows with a claim in either direction (bold: above 10%). Other lines: percentage read as better, each reading at its own false-claim rate. The share read is in the column `read` of `declared_b5.csv`.

**Table D24.** A Yearly Season, All Windows: Regressions.

| Series | Height | Weeks | Change | Regression, OLS | Regression, Prais–Winsten | Regression, REML | Regression, REML, end value kept |
|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 0.5 | 26+12 | no change | 6.9 | **10.3** | 8.0 | 8.0 |
| Simulated, r = 0 | 0.5 | 26+12 | step | 56.6 | 61.6 | 56.1 | 56.1 |
| Simulated, r = 0 | 0.5 | 12+8 | no change | 5.1 | **11.1** | 8.1 | 8.4 |
| Simulated, r = 0 | 0.5 | 12+8 | step | 35.0 | 45.9 | 37.7 | 38.1 |
| Simulated, r = 0 | 1.0 | 26+12 | no change | **12.0** | **15.2** | **11.7** | **11.8** |
| Simulated, r = 0 | 1.0 | 26+12 | step | 55.0 | 58.2 | 53.0 | 53.0 |
| Simulated, r = 0 | 1.0 | 12+8 | no change | 5.2 | **11.2** | 8.2 | 8.5 |
| Simulated, r = 0 | 1.0 | 12+8 | step | 35.8 | 46.6 | 37.9 | 38.4 |
| Simulated, r = .2 | 0.5 | 26+12 | no change | **11.4** | **10.8** | 8.1 | 8.1 |
| Simulated, r = .2 | 0.5 | 26+12 | step | 57.5 | 54.6 | 48.2 | 48.2 |
| Simulated, r = .2 | 0.5 | 12+8 | no change | 8.8 | **13.2** | 8.8 | 9.2 |
| Simulated, r = .2 | 0.5 | 12+8 | step | 39.8 | 44.1 | 34.5 | 35.6 |
| Simulated, r = .2 | 1.0 | 26+12 | no change | **16.6** | **14.6** | **10.8** | **10.8** |
| Simulated, r = .2 | 1.0 | 26+12 | step | 55.8 | 52.7 | 46.4 | 46.4 |
| Simulated, r = .2 | 1.0 | 12+8 | no change | 9.1 | **13.6** | 9.2 | 9.8 |
| Simulated, r = .2 | 1.0 | 12+8 | step | 39.8 | 44.1 | 34.6 | 35.8 |

*Notes*: Lines "no change": percentage of windows with a claim in either direction (bold: above 10%). Other lines: percentage read as better, each reading at its own false-claim rate. The share read is in the column `read` of `declared_b5.csv`.

**Table D25.** The Share of Seasonal Series the Two-Line Rule Reads.

| Series | Height | Weeks | Windows it reads |
|---|---|---|---|
| Simulated, r = 0 | 0.5 | 26+12 | 97.5 |
| Simulated, r = 0 | 0.5 | 12+8 | 97.0 |
| Simulated, r = 0 | 1.0 | 26+12 | 95.6 |
| Simulated, r = 0 | 1.0 | 12+8 | 96.5 |
| Simulated, r = .2 | 0.5 | 26+12 | 86.4 |
| Simulated, r = .2 | 0.5 | 12+8 | 91.8 |
| Simulated, r = .2 | 1.0 | 26+12 | 82.3 |
| Simulated, r = .2 | 1.0 | 12+8 | 91.7 |

*Notes*: Percentage of 20,000 series. Without a season the note's Table 8 has 97.3 and 96.7 at r = 0.

**Table D26.** A Start Chosen From the Past Alone: the Rate of "Better" With Nothing Changed.

| Series | Weeks | Selection | Stretches with no start | 4 weeks against 4, sign | all weeks, sign | two-line rule, 4 weeks left out | two-line rule, 4 weeks left in | chart, limits, month left out | chart, limits | chart, limits and run, month left out | chart, limits and run |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | worst month so far | 30.2 | 93.4 | 51.5 | 0.1 | 0.7 | 4.4 | 4.9 | 5.1 | 6.6 |
| Simulated, r = 0 | 26+12 | month over a threshold | 36.5 | 96.5 | 53.1 | 0.1 | 0.9 | 5.1 | 5.9 | 5.8 | 7.8 |
| Simulated, r = 0 | 26+12 | worst of all possible starts (the note) | 0.0 | 99.8 | 72.3 | 0.5 | 1.8 | 5.3 | 6.4 | 6.9 | 9.6 |
| Simulated, r = 0 | 16+8 | worst month so far | 18.9 | 88.9 | 52.8 | 0.4 | 2.1 | 4.9 | 5.4 | 5.2 | 6.3 |
| Simulated, r = 0 | 16+8 | month over a threshold | 33.2 | 95.4 | 56.6 | 0.3 | 2.2 | 6.1 | 6.7 | 6.3 | 7.6 |
| Simulated, r = 0 | 16+8 | worst of all possible starts (the note) | 0.0 | 99.9 | 78.2 | 0.9 | 5.0 | 6.2 | 7.5 | 7.0 | 9.7 |
| Simulated, r = .2 | 26+12 | worst month so far | 29.9 | 90.7 | 48.5 | 0.4 | 1.4 | 6.7 | 8.7 | 8.2 | **11.8** |
| Simulated, r = .2 | 26+12 | month over a threshold | 22.9 | 92.7 | 47.5 | 0.3 | 1.2 | 6.8 | 8.7 | 8.2 | **11.6** |
| Simulated, r = .2 | 26+12 | worst of all possible starts (the note) | 0.0 | 99.8 | 70.9 | 0.9 | 3.2 | 8.3 | **11.1** | **11.1** | **16.3** |
| Simulated, r = .2 | 16+8 | worst month so far | 19.3 | 85.6 | 48.4 | 0.7 | 3.1 | 6.1 | 7.6 | 6.6 | 9.0 |
| Simulated, r = .2 | 16+8 | month over a threshold | 19.9 | 90.8 | 50.4 | 0.6 | 3.2 | 6.8 | 8.7 | 7.2 | **10.0** |
| Simulated, r = .2 | 16+8 | worst of all possible starts (the note) | 0.0 | 99.7 | 76.2 | 1.8 | 7.5 | 8.8 | **12.0** | **10.3** | **15.8** |
| Simulated, r = .5 | 26+12 | worst month so far | 30.8 | 82.7 | 39.8 | 0.7 | 1.6 | **13.4** | **17.1** | **15.8** | **21.0** |
| Simulated, r = .5 | 26+12 | month over a threshold | 11.8 | 81.5 | 38.3 | 0.6 | 1.4 | **13.2** | **16.5** | **15.6** | **20.3** |
| Simulated, r = .5 | 26+12 | worst of all possible starts (the note) | 0.0 | 99.5 | 66.4 | 1.8 | 3.9 | **18.8** | **25.4** | **23.6** | **32.4** |
| Simulated, r = .5 | 16+8 | worst month so far | 19.3 | 75.5 | 38.9 | 1.1 | 3.2 | 9.7 | **12.9** | **10.3** | **14.2** |
| Simulated, r = .5 | 16+8 | month over a threshold | 9.6 | 78.0 | 38.2 | 0.8 | 3.0 | 9.5 | **12.6** | 10.0 | **13.9** |
| Simulated, r = .5 | 16+8 | worst of all possible starts (the note) | 0.0 | 99.5 | 72.0 | 4.0 | 9.7 | **16.3** | **23.6** | **18.3** | **28.2** |
| Simulated, r = .8 | 26+12 | worst month so far | 30.8 | 59.1 | 24.7 | 0.5 | 0.6 | **17.9** | **22.5** | **19.6** | **24.9** |
| Simulated, r = .8 | 26+12 | month over a threshold | 11.0 | 57.1 | 24.5 | 0.5 | 0.6 | **17.4** | **21.6** | **19.1** | **23.9** |
| Simulated, r = .8 | 26+12 | worst of all possible starts (the note) | 0.0 | 98.4 | 56.0 | 1.9 | 2.2 | **34.2** | **42.9** | **37.7** | **47.4** |
| Simulated, r = .8 | 16+8 | worst month so far | 20.4 | 53.7 | 23.6 | 1.4 | 2.2 | **11.2** | **15.7** | **11.5** | **16.1** |
| Simulated, r = .8 | 16+8 | month over a threshold | 9.0 | 54.1 | 23.0 | 1.4 | 2.1 | **10.8** | **14.9** | **11.2** | **15.4** |
| Simulated, r = .8 | 16+8 | worst of all possible starts (the note) | 0.0 | 98.3 | 63.0 | 6.5 | 9.7 | **27.9** | **38.8** | **29.3** | **41.3** |
| City requests | 26+12 | worst month so far | 27.3 | 66.4 [59.2, 73.1] | 17.2 [11.4, 23.2] | 1.5 [0.3, 3.0] | 3.5 [1.4, 5.9] | 7.3 [3.0, 11.5] | 7.8 [3.5, 13.3] | **10.2** [6.2, 15.2] | **11.0** [6.0, 16.5] |
| City requests | 26+12 | month over a threshold | 22.9 | 67.3 [59.4, 74.5] | 19.6 [14.2, 24.8] | 1.0 [0.0, 2.2] | 1.9 [0.8, 3.4] | 7.7 [3.6, 12.7] | 7.5 [4.0, 12.2] | 9.7 [5.5, 14.6] | **11.4** [7.7, 16.0] |
| City requests | 26+12 | worst of all possible starts (the note) | 0.0 | 98.4 [96.6, 99.7] | 47.7 [39.6, 54.9] | 4.4 [1.6, 7.3] | 7.8 [4.4, 11.5] | **13.6** [8.9, 18.5] | **14.9** [10.4, 19.9] | **17.7** [13.0, 22.6] | **23.7** [17.5, 29.9] |
| City requests | 16+8 | worst month so far | 17.4 | 62.9 [57.1, 69.2] | 24.3 [19.3, 29.1] | 0.7 [0.1, 1.4] | 3.0 [1.4, 4.9] | 7.7 [5.0, 10.3] | 9.5 [6.9, 12.7] | 8.5 [5.9, 11.6] | **10.8** [7.4, 13.9] |
| City requests | 16+8 | month over a threshold | 18.6 | 60.3 [52.8, 66.7] | 24.6 [19.0, 31.1] | 1.0 [0.0, 2.3] | 2.4 [1.0, 4.2] | 6.0 [3.1, 9.5] | 7.9 [4.7, 11.9] | 6.2 [3.3, 9.6] | **10.0** [6.1, 14.1] |
| City requests | 16+8 | worst of all possible starts (the note) | 0.0 | 97.5 [95.6, 98.9] | 59.3 [52.0, 66.3] | 4.9 [2.5, 7.8] | **12.6** [8.5, 17.1] | **17.4** [12.3, 22.6] | **23.4** [17.4, 29.0] | **20.1** [15.2, 25.3] | **28.9** [23.4, 34.9] |
| Product sales | 26+12 | worst month so far | 50.5 | 67.5 [63.5, 71.5] | 21.7 [18.5, 25.1] | 2.3 [1.3, 3.4] | 4.2 [2.9, 5.5] | 2.8 [1.6, 4.3] | 4.1 [2.6, 5.9] | 5.3 [3.7, 7.1] | 7.8 [5.7, 9.7] |
| Product sales | 26+12 | month over a threshold | 54.1 | 75.8 [71.5, 79.4] | 26.9 [23.3, 31.1] | 3.1 [1.9, 4.4] | 5.7 [4.2, 7.4] | 3.0 [1.6, 4.5] | 4.7 [2.8, 6.5] | 6.3 [4.4, 8.5] | 9.3 [6.6, 11.7] |
| Product sales | 26+12 | worst of all possible starts (the note) | 0.0 | 97.9 [97.0, 98.7] | 59.1 [57.1, 61.1] | 8.3 [6.8, 10.0] | **11.5** [9.8, 13.3] | 7.4 [6.0, 8.9] | 8.2 [6.9, 10.1] | **18.0** [15.8, 20.1] | **21.0** [18.7, 23.1] |
| Product sales | 16+8 | worst month so far | 26.4 | 70.0 [66.5, 73.3] | 30.1 [27.1, 33.3] | 0.8 [0.3, 1.5] | 3.1 [2.1, 4.4] | 4.0 [2.7, 5.3] | 4.2 [3.0, 5.6] | 4.6 [3.3, 6.1] | 5.6 [4.0, 7.3] |
| Product sales | 16+8 | month over a threshold | 38.3 | 75.7 [72.3, 79.1] | 28.4 [24.5, 32.3] | 1.2 [0.6, 2.0] | 2.9 [1.7, 4.1] | 3.4 [2.0, 4.7] | 4.1 [2.7, 5.6] | 4.0 [2.8, 5.5] | 5.6 [3.9, 7.4] |
| Product sales | 16+8 | worst of all possible starts (the note) | 0.0 | 98.9 [98.3, 99.5] | 66.1 [63.6, 68.7] | 6.1 [4.8, 7.6] | **14.0** [12.1, 15.9] | 9.4 [7.9, 11.2] | **10.1** [8.3, 11.8] | **14.0** [12.1, 16.3] | **17.5** [15.3, 19.5] |

*Notes*: Percentage of windows read as better; all windows that have a start, a refusal of the two-line rule counted as no claim. Bold: above 10% (not applied to the two sign readings). `declared_b7.csv` has "worse", the intervals of simulated rows and the comparison with the note's files.

**Table D27.** The Two-Line Rule Under Each Selection, on the Windows It Reads.

| Series | Weeks | Selection | Left out: windows read | Left out: better | Left out: worse | Left in: windows read | Left in: better | Left in: worse |
|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | worst month so far | 98.7 | 0.1 | 1.3 | 97.5 | 0.7 | 0.1 |
| Simulated, r = 0 | 26+12 | month over a threshold | 98.1 | 0.1 | 1.4 | 96.4 | 1.0 | 0.1 |
| Simulated, r = 0 | 26+12 | worst of all possible starts (the note) | 98.3 | 0.5 | 0.4 | 96.8 | 1.9 | 0.0 |
| Simulated, r = 0 | 16+8 | worst month so far | 98.1 | 0.4 | 3.5 | 96.2 | 2.2 | 0.2 |
| Simulated, r = 0 | 16+8 | month over a threshold | 97.5 | 0.3 | 3.7 | 94.7 | 2.3 | 0.0 |
| Simulated, r = 0 | 16+8 | worst of all possible starts (the note) | 97.5 | 1.0 | 1.1 | 95.2 | 5.3 | 0.0 |
| Simulated, r = .2 | 26+12 | worst month so far | 93.2 | 0.4 | 3.2 | 86.6 | 1.6 | 0.3 |
| Simulated, r = .2 | 26+12 | month over a threshold | 91.8 | 0.3 | 3.5 | 84.2 | 1.4 | 0.2 |
| Simulated, r = .2 | 26+12 | worst of all possible starts (the note) | 90.8 | 1.0 | 1.0 | 82.8 | 3.9 | 0.0 |
| Simulated, r = .2 | 16+8 | worst month so far | 94.7 | 0.7 | 6.7 | 87.8 | 3.5 | 0.5 |
| Simulated, r = .2 | 16+8 | month over a threshold | 94.1 | 0.7 | 6.9 | 85.1 | 3.7 | 0.2 |
| Simulated, r = .2 | 16+8 | worst of all possible starts (the note) | 93.0 | 2.0 | 2.1 | 84.5 | 8.9 | 0.0 |
| Simulated, r = .5 | 26+12 | worst month so far | 62.5 | 1.0 | 11.1 | 42.6 | 3.8 | 1.5 |
| Simulated, r = .5 | 26+12 | month over a threshold | 60.5 | 1.1 | 11.4 | 40.5 | 3.5 | 1.6 |
| Simulated, r = .5 | 26+12 | worst of all possible starts (the note) | 56.3 | 3.2 | 3.4 | 35.6 | **11.0** | 0.0 |
| Simulated, r = .5 | 16+8 | worst month so far | 82.1 | 1.3 | 17.1 | 61.2 | 5.2 | 1.9 |
| Simulated, r = .5 | 16+8 | month over a threshold | 81.7 | 1.0 | 17.8 | 59.1 | 5.0 | 1.2 |
| Simulated, r = .5 | 16+8 | worst of all possible starts (the note) | 79.0 | 5.0 | 4.6 | 58.6 | **16.6** | 0.0 |
| Simulated, r = .8 | 26+12 | worst month so far | 23.8 | 2.1 | 29.2 | 10.8 | 5.6 | 6.8 |
| Simulated, r = .8 | 26+12 | month over a threshold | 23.6 | 2.0 | 31.6 | 10.3 | 5.6 | 8.0 |
| Simulated, r = .8 | 26+12 | worst of all possible starts (the note) | 20.8 | 9.2 | 6.1 | 10.6 | **20.4** | 0.1 |
| Simulated, r = .8 | 16+8 | worst month so far | 63.5 | 2.2 | 34.8 | 35.6 | 6.1 | 7.6 |
| Simulated, r = .8 | 16+8 | month over a threshold | 64.0 | 2.2 | 37.0 | 34.3 | 6.2 | 6.2 |
| Simulated, r = .8 | 16+8 | worst of all possible starts (the note) | 61.2 | **10.7** | 5.5 | 39.9 | **24.2** | 0.1 |
| City requests | 26+12 | worst month so far | 75.5 | 1.6 [0.3, 3.2] | 33.4 [24.5, 43.1] | 60.5 | 6.1 [2.3, 11.1] | 16.9 [8.6, 26.9] |
| City requests | 26+12 | month over a threshold | 69.1 | 1.1 [0.0, 2.4] | 32.7 [23.7, 42.9] | 63.9 | 2.6 [0.9, 4.6] | 12.1 [6.0, 19.3] |
| City requests | 26+12 | worst of all possible starts (the note) | 74.9 | 6.0 [2.1, 11.5] | 8.1 [4.4, 13.0] | 64.0 | **12.4** [6.4, 19.2] | 0.8 [0.0, 2.4] |
| City requests | 16+8 | worst month so far | 86.4 | 0.8 [0.1, 1.6] | 31.8 [25.8, 38.6] | 77.1 | 3.4 [1.6, 5.6] | 8.8 [4.8, 13.1] |
| City requests | 16+8 | month over a threshold | 87.4 | 1.0 [0.0, 2.3] | 34.3 [27.6, 41.1] | 76.2 | 2.7 [1.1, 4.4] | 8.7 [4.4, 13.4] |
| City requests | 16+8 | worst of all possible starts (the note) | 87.0 | 5.4 [2.6, 8.4] | 6.3 [3.1, 10.3] | 74.4 | **17.6** [11.1, 24.7] | 0.1 [0.0, 0.6] |
| Product sales | 26+12 | worst month so far | 96.2 | 2.5 [1.4, 3.6] | 28.0 [24.2, 31.4] | 91.7 | 6.1 [4.2, 8.2] | 6.1 [4.0, 8.3] |
| Product sales | 26+12 | month over a threshold | 96.5 | 3.4 [2.3, 4.8] | 26.5 [22.9, 30.2] | 92.2 | 8.4 [6.1, 10.6] | 4.8 [2.7, 6.6] |
| Product sales | 26+12 | worst of all possible starts (the note) | 96.1 | 9.0 [7.2, 10.6] | 4.7 [3.5, 6.0] | 92.2 | **14.7** [12.4, 17.2] | 0.3 [0.0, 0.7] |
| Product sales | 16+8 | worst month so far | 96.3 | 0.9 [0.3, 1.4] | 20.4 [18.1, 23.4] | 93.0 | 3.4 [2.2, 4.6] | 2.8 [1.5, 4.1] |
| Product sales | 16+8 | month over a threshold | 95.8 | 1.3 [0.6, 2.0] | 23.5 [20.1, 26.7] | 92.5 | 3.3 [1.9, 4.7] | 1.7 [0.7, 2.8] |
| Product sales | 16+8 | worst of all possible starts (the note) | 96.5 | 6.6 [5.2, 8.5] | 5.0 [3.7, 6.5] | 93.5 | **16.3** [13.9, 18.4] | 0.1 [0.0, 0.3] |

*Notes*: Percentages. Bold: above 10%.

**Table D28.** Four Weeks Against Four: the Two Expectations Stated Beforehand.

| Series | Weeks | (a) better | (a) above 50% | (a) below the note's selection | (b) better | (b) above 50% | (b) below the note's selection | The note's selection |
|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 93.4 | yes | yes | 96.5 | yes | yes | 99.8 |
| Simulated, r = 0 | 16+8 | 88.9 | yes | yes | 95.4 | yes | yes | 99.9 |
| Simulated, r = .2 | 26+12 | 90.7 | yes | yes | 92.7 | yes | yes | 99.8 |
| Simulated, r = .2 | 16+8 | 85.6 | yes | yes | 90.8 | yes | yes | 99.7 |
| Simulated, r = .5 | 26+12 | 82.7 | yes | yes | 81.5 | yes | yes | 99.5 |
| Simulated, r = .5 | 16+8 | 75.5 | yes | yes | 78.0 | yes | yes | 99.5 |
| Simulated, r = .8 | 26+12 | 59.1 | yes | yes | 57.1 | yes | yes | 98.4 |
| Simulated, r = .8 | 16+8 | 53.7 | yes | yes | 54.1 | yes | yes | 98.3 |
| City requests | 26+12 | 66.4 | yes | yes | 67.3 | yes | yes | 98.4 |
| City requests | 16+8 | 62.9 | yes | yes | 60.3 | yes | yes | 97.5 |
| Product sales | 26+12 | 67.5 | yes | yes | 75.8 | yes | yes | 97.9 |
| Product sales | 16+8 | 70.0 | yes | yes | 75.7 | yes | yes | 98.9 |

*Notes*: (a) the worst month so far; (b) a month over a threshold. The declaration states the expectations for every correlation; the public rows are given for completeness.

For the note's selection on the public sets, 32 lines are compared with `rates.csv` and `added_r1.csv`; 32 are equal and 0 differ.

**Table D29.** After the Worst Month, the Two-Line Rule on the Windows It Reads.

| Series | Weeks | Left out, windows it reads | Left in, windows it reads | Left out, windows both read | Left in, windows both read | Read, left out | Read, left in | Read by both | Series with no window read (out / in) |
|---|---|---|---|---|---|---|---|---|---|
| Simulated, r = 0 | 26+12 | 0.6 | 1.8 | 0.6 | 1.8 | 98.2 | 96.4 | 95.8 | 35 / 72 |
| Simulated, r = 0 | 16+8 | 1.0 | 4.6 | 1.0 | 4.5 | 98.1 | 95.1 | 94.2 | 38 / 98 |
| Simulated, r = .2 | 26+12 | 0.8 | 3.9 | 0.9 | 3.8 | 90.8 | 81.5 | 79.8 | 183 / 370 |
| Simulated, r = .2 | 16+8 | 1.5 | 8.3 | 1.6 | 8.4 | 93.0 | 85.7 | 83.0 | 140 / 287 |
| Simulated, r = .5 | 26+12 | 3.3 | 9.1 | 5.2 | 9.3 | 57.3 | 35.0 | 33.0 | 854 / 1300 |
| Simulated, r = .5 | 16+8 | 5.1 | **16.4** | 6.4 | **16.1** | 80.4 | 59.4 | 56.0 | 392 / 812 |
| Simulated, r = .8 | 26+12 | 9.0 | **24.1** | **12.7** | **21.7** | 21.1 | 10.8 | 9.4 | 1578 / 1784 |
| Simulated, r = .8 | 16+8 | **10.3** | **24.0** | **13.6** | **24.1** | 62.3 | 40.0 | 36.6 | 754 / 1201 |
| City requests | 26+12 | 6.0 [2.4, 10.6] | **12.4** [7.2, 19.3] | 6.3 [2.3, 12.0] | **12.6** [6.8, 19.3] | 74.9 | 64.0 | 61.8 | 5 / 11 |
| City requests | 16+8 | 5.4 [2.5, 8.6] | **17.6** [11.1, 24.9] | 7.2 [3.3, 11.4] | **16.4** [10.3, 23.6] | 87.0 | 74.4 | 72.2 | 1 / 2 |
| Product sales | 26+12 | 9.0 [7.2, 10.8] | **14.7** [11.8, 17.0] | **10.8** [8.6, 13.0] | **14.8** [12.4, 17.6] | 96.1 | 92.2 | 90.8 | 6 / 9 |
| Product sales | 16+8 | 6.6 [5.2, 8.1] | **16.3** [14.1, 18.4] | 7.7 [5.9, 9.4] | **16.3** [13.7, 18.7] | 96.5 | 93.5 | 92.0 | 3 / 9 |

*Notes*: Percentage of windows read as better with nothing changed, start after the worst four weeks (the windows of the note's Table 5). Bold: above 10%. Public sets: averaged within a series over its readable windows, [95% interval, whole series resampled].
