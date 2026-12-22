# Explainable AI for chronic kidney disease

How well can kidney trouble be suspected from things a clinic can ask or measure, without a blood or urine test? And can the model say exactly why?

This project answers both with public CDC survey data (NHANES, August 2021 to August 2023), a model whose explanations are exact, and an interactive dashboard.

**[Open the live dashboard](https://ckd-explainable-ai-imbnvfjknegkvdhrbh46z8.streamlit.app/)**

![The filter: 834 test people as dots above and below a membrane](docs/images/filter.png)

> For research and teaching only. It does not diagnose anyone and must not guide care.

## Results

Measured on the same 834 held-out people as the first version of this project.

| Model | PR-AUC (95% range) | ROC-AUC (95% range) | Cases found | Cut-off |
|---|---|---|---:|---:|
| First version, logistic regression (reproduced) | 0.439 (0.376 to 0.522) | 0.773 (0.729 to 0.817) | 15% | 50% |
| **Additive logistic (used)** | **0.540** | **0.831** | **84%** | **12.6%** |
| Random forest | 0.560 | 0.844 | 87% | 13.6% |
| Gradient boosting | 0.551 | 0.841 | 87% | 11.7% |

Read these with care:

- **Most of the jump from 15% to 84% is the cut-off.** With as many false alarms as the new model, the first version would have found 76%. Better inputs account for the rest: PR-AUC rose by 0.100 (95% range 0.031 to 0.162).
- **Two in three people the model flags have no marker.** Precision is 33%.
- **It works unevenly by age.** It finds 23% of cases under 40. Over 70 it finds 99%, but by flagging nearly everyone.
- **Expect less on new people.** Cross-validated PR-AUC is 0.48 for all three new models. This test group is a little easier than average.

The three new models tie in cross-validation. The additive one is used because each prediction splits exactly into one effect per answer. See the [model card](docs/model-card.md).

## The dashboard

| | |
|---|---|
| ![A form whose answers colour the pads of a dipstick](docs/images/person.png) | ![A curve of what the model learned about age](docs/images/drivers.png) |
| **Try a person.** Each pad shows what one answer does to the risk. | **What drives it.** The curves are the whole model. |

The design takes the kidney's own job as its idea. The cut-off is the pore size of a filter: move it and people pass through or are held back. All scoring happens in the browser, so answers never leave the page.

## Run it

Needs Python 3.11 or newer. Node 20.19 or newer is needed only to change the dashboard.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
ckd-xai serve            # dashboard and API on http://127.0.0.1:8000
```

The trained model and the built dashboard are in the repository. To rebuild them:

```bash
ckd-xai download         # about 13 MB from the CDC
ckd-xai train            # about one minute
cd web && npm ci && npm run build
```

Other ways in:

- `streamlit run dashboard/app.py` runs what the live site runs.
- `make test` and `make lint` run every check that CI runs.
- `http://127.0.0.1:8000/docs` describes the API.

```bash
curl -X POST http://127.0.0.1:8000/api/v1/assess \
  -H 'content-type: application/json' \
  -d '{"age": 74, "sex": "Female", "diabetes": "Yes", "systolic": 152}'
```

## Structure

```text
src/ckd_xai/        Python package
  data/             download, cohort and target, feature registry, split
  modeling/         pipelines, training, evaluation, explanations, scorecard export
  serving/          prediction service and HTTP API
  cli.py            ckd-xai download | train | serve
web/                dashboard source (React, TypeScript)
dashboard/          Streamlit host and the built page
artifacts/          trained model, report and test cases written by training
tests/              Python tests
docs/               model card and architecture
archive/v1/         results and reports of the first version
```

[How the parts fit together](docs/architecture.md)

## What counts as a case

A person is positive when, on the one survey visit, eGFR is below 60 mL/min/1.73 m² (2021 CKD-EPI equation) or the urine albumin to creatinine ratio is 30 mg/g or more. Of 5,552 adults, 949 were. Chronic kidney disease needs such findings to last three months or more, which a single visit cannot show.

## Data and credits

- [NHANES August 2021 to August 2023](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2021-2023), CDC National Center for Health Statistics.
- Colours: Sanzo Wada, *A Dictionary of Color Combinations*, no. 336.
- Typefaces: Hepta Slab and Atkinson Hyperlegible Next (SIL Open Font License).
