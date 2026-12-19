# Weather Observations Analyzer

A command-line Python program to enter and analyze temperature (°C) and rainfall (mm) observations for a set of days. No external dependencies.

## Project structure

```
weather-observations/
├── main.py              # entry point
├── weather/
│   ├── models.py        # Observation data class + validation
│   ├── analysis.py      # all calculations
│   ├── report.py        # text tables / summary formatting
│   └── cli.py           # interactive menu
└── tests/
    └── test_analysis.py
```

## Run

```
python main.py
```

## Run tests

```
python -m unittest discover -s tests -v
```

## Features

| # | Requirement | Menu option |
|---|-------------|-------------|
| 1 | Enter temperature and rainfall per day | 1 |
| 2 | Display all observations | 2 |
| 3 | Average temperature | 3 |
| 4 | Highest / lowest temperature | 4 |
| 5 | Day with highest rainfall | 5 |
| 6 | Total and average rainfall | 6 |
| 7 | Days with rainfall above a threshold | 7 |
| 8 | Classify days as hot / moderate / cold | 8 |
| 9 | Compare temperatures across days | 9 |
| 10 | Summary of observations | 10 |

## Classification ranges

Defined in `weather/analysis.py` (`COLD_BELOW`, `HOT_ABOVE`); edit them to change the ranges.

- **Cold**: below 15 °C
- **Moderate**: 15 – 30 °C (inclusive)
- **Hot**: above 30 °C

## Notes

- "Above a threshold" means strictly greater than the threshold.
- Comparison shows each day's difference from the average, change from the previous day, and a warmth rank (1 = warmest).
- Input is validated: numbers only, rainfall cannot be negative, temperature must be between -90 and 60 °C.
