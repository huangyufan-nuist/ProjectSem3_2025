$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

python src/prepare_dataset.py --source simulated
python src/preprocess.py
python src/analyze.py
python src/model_regression.py
python src/model_lstm.py
python src/evaluate.py
