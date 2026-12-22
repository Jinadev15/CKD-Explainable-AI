# Model card

## Purpose

Estimate the chance that an adult has a CKD-associated kidney marker on a single visit, using only questions and measurements that need no blood or urine. The model is for research and teaching. It is not a screening or diagnostic tool.

## Data

- NHANES August 2021 to August 2023: 11,933 people, 8,153 adults, 5,552 with both kidney markers.
- 949 positive (17.1% unweighted, 13.9% after survey weights).
- Split 3,886 / 832 / 834 for training, validation and test. The split is identical to the first version's, and `tests/test_original_split.py` proves it against the values that version saved.

## Inputs

Age, sex, income to poverty ratio, smoking, body mass index, waist, systolic and diastolic pressure, pulse, and told histories of high blood pressure, diabetes, high cholesterol, cholesterol medicine, heart disease and stroke.

- **Kidney laboratory values are excluded**, including urea and uric acid. They define or directly reflect the outcome.
- **Race and ethnicity is excluded.** Removing it did not change cross-validated PR-AUC (0.391 with and without). It is used only to check the model.
- **Age and sex are included.** The first version left them out because they are terms in the eGFR equation. They are known before any test, so using them leaks nothing at prediction time, but part of their effect does come from the definition of the outcome.

## Model

Logistic regression on a smooth curve per number and a step per category. Missing answers are filled with the training median or most common level. Numbers are limited to the 1st to 99th percentile, because a handful of people at the extremes otherwise bend the curves.

The model has no interactions, so the Shapley value of each input is its own term minus that term's average. Explanations are exact, not sampled.

## Choices and what they were based on

| Choice | Based on |
|---|---|
| Input set, penalties, tree settings | Cross-validation on training people |
| Cut-off, 12.6% | Out-of-fold training predictions, set to find 80% of cases |
| Additive model over the forest and boosting | A tie in cross-validation (0.480, 0.479, 0.482), plus exact explanations |

The two tree models scored slightly higher on the test group. Switching to them for that reason would mean choosing on test data.

## Performance

Test group of 834 at the 12.6% cut-off: sensitivity 84%, specificity 65%, precision 33%, negative predictive value 95%, Brier score 0.107. Sensitivity on the validation group was 82%.

Results by group come from out-of-fold predictions for the 3,886 training people.

| Group | Cases found | Rightly let through |
|---|---:|---:|
| 18 to 39 | 23% | 95% |
| 40 to 59 | 60% | 75% |
| 60 to 69 | 87% | 47% |
| 70 and over | 99% | 10% |
| Women | 77% | 66% |
| Men | 83% | 64% |

Cases found also vary by ethnicity, from 63% (Mexican American, 35 cases) to 84% (Black, 116 cases). The smaller groups are too small for firm conclusions.

## Limits

- One visit cannot establish chronic disease.
- History is self-reported, and NHANES records ages over 80 as 80.
- There is no external validation.
- Training and scores ignore the survey design. Only the national prevalence uses the weights.
- Effects are associations. The effect of cholesterol medicine, for example, says who takes it and not what it does.

## Changed since the first version

- Training code is in the repository. It was not before, so results could not be repeated.
- "Refused" (code 7) is treated as missing. Only "don't know" (code 9) was.
- The cut-off is chosen for the task and not left at 50%.
- Every score carries a 95% range.
- The first version's logistic regression was rebuilt and scores 0.439 against the 0.4395 it published. Its forest and boosting settings were not recorded, so those two are quoted from its results.
