# Forecast Evaluation

[Русский](README.md) · [Compare forecasts](https://morty00933.github.io/forecaster/#lab)

Build a fixed grid of item IDs and 52 Mondays with `grid`. Compute item-level errors with `evaluate` before aggregating volumes. Missing predictions count as zero and reduce coverage. Missing actuals, duplicates, negative values and unexpected keys fail validation.

FA is max(0, 1 − WAPE). Positive bias means overforecasting. Acceptance requires at least 90% FA, absolute bias up to 5% and full coverage. If total volume is zero, use MAE and excess volume. `breakdown` splits a year into four 13-week windows. `compare` estimates a paired 95% interval with 2,000 moving-block samples of four weeks.

On Python 3.11 run `python -m pip install -r requirements.txt .`, `python example.py` and `python -m unittest discover -s tests`. The example uses 100 synthetic series.
