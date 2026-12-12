#!/bin/sh
cd "$(dirname "$0")/.." || exit 1

python src/prepare_dataset.py --source simulated
python src/preprocess.py
python src/analyze.py
python src/model_regression.py
python src/model_lstm.py
python src/evaluate.py
