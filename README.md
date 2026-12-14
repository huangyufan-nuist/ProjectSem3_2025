# ProjectSem3_2025

Raspberry Pi based soil moisture monitoring and temperature trend prediction,
managed with a single two-week sprint of ten working days.

## Structure

- `src/collect_sensor.py` reads the FC-28 soil moisture sensor on the Pi and logs CSV.
- `src/config.py` holds paths, target column, features, sequence length, forecast horizon and random seed.
- `src/prepare_dataset.py` builds a unified CSV from local collection, a public UCI dataset, or simulated data.
- `src/preprocess.py` applies median and moving-average denoising and min-max normalization.
- `src/analyze.py` computes descriptive statistics and draws time-series plots.
- `src/dataset.py` builds shared sliding-window samples from the normalized series.
- `src/model_regression.py` builds a multi-step ridge regression forecast.
- `src/model_lstm.py` builds a lightweight LSTM forecast.
- `src/evaluate.py` compares the ridge model, a persistence baseline and the LSTM with MAE, RMSE and R2.
- `docs/burndown.xlsx` holds the product backlog, sprint backlog and burndown chart.
- `docs/Lab.docx` and `docs/Quiz.docx` hold the completed Agile class exercises.
- `docs/figures/` stores generated plots used in the report.

## Setup

Computer side, for the pipeline, models, figures and report:

```
pip install -r requirements.txt
```

Raspberry Pi side, for sensor GPIO access only:

```
pip install -r requirements-pi.txt
```

## Run the pipeline

```
python src/prepare_dataset.py --source mixed
python src/preprocess.py
python src/analyze.py
python src/model_regression.py
python src/model_lstm.py
python src/evaluate.py
```

Use `--source local --file <csv>` for collected data and `--source uci` for the public dataset.

## Scope

The report, commit history and demo video link are collected in `docs/`.
