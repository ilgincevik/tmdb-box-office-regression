# What Goes With Higher Box Office Revenue?

A regression analysis of 3,835 films (2010–2024) from TMDB, asking which things known before release go with higher worldwide box office revenue, by how much, and how reliably.

**[Read the full analysis (knitted R Markdown)](https://ilgincevik.github.io/tmdb-box-office-regression/)** · **[Management report (PDF)](report/box_office_report.pdf)**

## Headline findings

- **Budget is the strongest factor.** For a U.S. film at an average budget, a 10% larger budget goes with about 11% more revenue, rising to nearly 14% at high budgets. The payoff is about 2 percentage points lower outside the U.S.
- **Genre goes with revenue once budget is held fixed.** In this sample, Animation/Family, Horror and Comedy films earned about 2.4×, 2.7× and 1.7× the revenue of Drama films at the same budget. This is an association, not evidence that switching genres would raise revenue. Action and Sci-Fi show no clear difference from Drama.
- **Timing and shocks.** Revenue in the COVID years (2020–21) was about 44% lower; fall releases earn about 17% less than spring.
- **Accuracy is limited.** The model explains about half the variation in revenue. A typical prediction is off by a factor of about 5 in either direction, so a film predicted at $20M could plausibly earn anywhere from roughly $4M to $100M (median miss about $13M). That is too wide to plan a single film around; the model is better for comparing options than for forecasting.

![Budget curve](figures/budget_curve.png)
![Genre effects](figures/genre_effects.png)

## Approach

1. **Data cleaning and audit.** 17,978 raw records reduced to 3,835 after removing missing or implausible financials and 9 verified errors; 60 films were checked against outside sources.
2. **Model.** Log-log OLS: log revenue on centered log budget and its square, log runtime, release year, a COVID flag, genre, language, U.S. production, release season, and a budget × U.S. production interaction.
3. **Variable selection.** Stepwise (AIC/BIC), best subsets and partial F-tests. Stepwise BIC stopped early, so models were compared directly.
4. **Diagnostics.** VIFs (multicollinearity), Breusch-Pagan with HC3 robust standard errors (heteroscedasticity), Durbin-Watson and Breusch-Godfrey (autocorrelation).
5. **Validation.** 80/20 hold-out and 10-fold cross-validation, plus sensitivity checks that drop the 48 most extreme residuals and eight streaming-first titles.

![Predicted vs. actual](figures/predicted_vs_actual.png)

## Who got dropped? (selection check)

Cleaning removed 13,873 of 17,978 records (77%) because budget or revenue was missing or zero. To see how much that matters, I compared the dropped and kept records on fields available for both (script: [`analysis/dropped_vs_kept.py`](analysis/dropped_vs_kept.py)):

| | Dropped (n = 13,873) | Kept (n = 4,105) |
|---|---:|---:|
| U.S.-produced | 43.9% | 66.6% |
| English original language | 55.3% | 71.7% |
| Median runtime (min) | 96 | 107 |
| Median vote count | 118 | 909 |
| Median popularity | 1.1 | 2.7 |
| Action as first genre | 8.8% | 16.8% |

The kept films are more often U.S.-produced and English-language, longer, more popular and more heavily reviewed, and more often Action. The conclusions therefore describe films that report budget and revenue, which skew toward larger and better-known releases, and may not hold for small or foreign releases that rarely report financials.

## Limitations and next steps

- **Selection.** See the table above. Results should not be generalized to films that lack budget and revenue data.
- **Prediction width.** The typical miss is a factor of about 5, so the model is a benchmarking tool, not a forecast. Cast, marketing and franchise data, which are not in this dataset, would be the first thing to add.
- **Screening rule.** A flag that triggers only when a film differs from the model by more than about 5× will rarely fire. A tighter rule would need a better model, so the model is best used as a sanity check on a budget, not an alarm.
- **Nominal dollars.** Budgets and revenue are not inflation-adjusted, so the release-year coefficient mixes inflation with real market change. Next step: deflate both with CPI and refit.
- **Association, not cause.** Genre, runtime and timing effects may reflect what else goes with them (budget level, film type), so they describe patterns in past releases and are not decisions to copy.

## Reproduce

1. Download the dataset (see [`data/README.md`](data/README.md)) and place it in `data/`.
2. Open `analysis/analysis.Rmd` in RStudio and knit it. Seeds are fixed (2222 for the hold-out and cross-validation splits).

Required R packages are loaded at the top of the Rmd.

## Data

Christiawan, E. (2026). *TMDB Raw Movie Dataset (2010–2025) – 17,978 Records (v1).* Zenodo. https://doi.org/10.5281/zenodo.21920642 (CC BY 4.0).

## Authors

Ilgin Cevik and Trang Phan
