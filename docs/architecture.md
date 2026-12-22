# Architecture

```text
CDC files -> data/ -> modeling/ -> artifacts/report.json  -> web/ -> dashboard/static/index.html
                               -> artifacts/model.joblib -> serving/ (HTTP API)
                               -> artifacts/golden.json  -> tests that both score alike
```

## One feature registry

`src/ckd_xai/data/features.py` is the only list of inputs. It holds each input's source columns, how to derive it, its label, unit, limits and levels. Training, the API's validation, the exported scorecard and the dashboard form all read it. To add an input, add one entry and retrain.

## One model, two scorers

An additive model can be written as a table: a base value plus one number per answer. Training exports that table inside `report.json`, and the dashboard adds it up in the browser. That gives instant feedback, works on any static host, and keeps health answers on the person's device.

The API uses the scikit-learn model itself. Training writes 40 test cases with the Python answer to `golden.json`. Both test suites check against it, so the two cannot drift apart unnoticed.

## One page, three hosts

Vite builds the dashboard into a single HTML file with scripts, styles and fonts inside. FastAPI, Streamlit and any static host serve that same file. It is committed because Streamlit Community Cloud cannot run a Node build. CI rebuilds it and fails if it differs from the source.

## Dashboard code

- `web/src/lib` holds logic without any drawing: scoring, metrics, and the seating and motion of the filter. This is where most tests are.
- `web/src/components` holds the charts and the filter canvas.
- `web/src/views` holds one file per tab.
- `web/src/styles/tokens.css` holds the four inks, type and spacing. Other colours are those four thinned.

Motion has two jobs: showing people cross the filter when the cut-off moves, and showing a pad develop when an answer changes. Both are replaced by an instant change when the system asks for reduced motion.

## Safety of the model file

`model.joblib` is a Python pickle, which can run code when loaded. Load only the file in this repository or one you trained. The service refuses a file built with a different scikit-learn minor version.
