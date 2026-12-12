# Data Source

The pipeline reads one unified CSV with these columns:

- `timestamp`
- `temperature_c`
- `humidity_pct`
- `soil_moisture_pct`

Three source modes are supported in `src/prepare_dataset.py`.

## Local collection from Raspberry Pi

Run `src/collect_sensor.py` on the Pi. It appends readings to `data/raw/pi_collected.csv`.
Copy that file to a computer and run:

```
python src/prepare_dataset.py --source local --file data/raw/pi_collected.csv
```

A soil sensor without an ADC module reports a digital wet or dry level only.
Analog moisture values need an ADC such as the MCP3008.

## Public dataset

The UCI Appliances Energy Prediction dataset provides indoor temperature and
relative humidity readings. Run:

```
python src/prepare_dataset.py --source uci
```

Temperature maps to `T1` and humidity maps to `RH_1`. Soil moisture is not
available in that dataset and is left empty.

## Simulated data

For pipeline testing when hardware collection is not available:

```
python src/prepare_dataset.py --source simulated
```

The simulated series follows a daily temperature and humidity cycle and a
gradually drying soil profile with Gaussian noise. It must not be described as
real sensor readings in the final report.
