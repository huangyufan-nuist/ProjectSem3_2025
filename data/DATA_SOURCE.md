# Data Source

The pipeline reads one unified CSV with these columns:

- `timestamp`
- `temperature_c`
- `humidity_pct`
- `soil_moisture_pct`

## Final source: mixed

Nighttime power loss prevents a two-day continuous collection on the Pi.
The final run uses the mixed mode.

- `temperature_c` and `humidity_pct` come from the UCI Appliances Energy
  Prediction public dataset, mapped from `T1` and `RH_1`.
- `soil_moisture_pct` is a generated gradual drying curve.

```
python src/prepare_dataset.py --source mixed
```

The report must state temperature and humidity come from a public dataset
and soil moisture is generated or simulated. It must not be described as
Pi field collection.

## Other supported modes

### Simulated

All three series are generated for pipeline testing.

```
python src/prepare_dataset.py --source simulated
```

### Local collected

`src/collect_sensor.py` on the Pi appends readings to
`data/raw/pi_collected.csv`. Copy the file to a computer and run:

```
python src/prepare_dataset.py --source local --file data/raw/pi_collected.csv
```

A soil sensor without an ADC module reports a digital wet or dry level only.
Analog moisture values need an ADC such as the MCP3008.

### UCI only

Temperature and humidity from the public dataset, soil moisture left empty.

```
python src/prepare_dataset.py --source uci
```
