# Egypt Weather Analysis

Analysis of weather data across all 27 Egyptian governorates (2000–2025), using data from the NASA POWER API.

The analysis compares governorates by average temperature, rainfall, and humidity, tracks yearly averages, and checks how each measure correlates with time.

## Highlights

- **Hottest governorate:** Aswan, averaging about 26.14 °C
- **Coolest governorate:** North Sinai, averaging about 20.77 °C
- **Highest rainfall:** Matrouh
- **Highest humidity:** Port Said, averaging about 74.86%

Full numbers are in the ranking table below.

## Results

- [Governorate Ranking](.vscode/Egypt-weather-Analysis/governorate_ranking.md) — all 27 governorates ranked by temperature, rainfall, and humidity
- [Yearly Averages](.vscode/Egypt-weather-Analysis/yearly_averages.md) — average temperature, rainfall, and humidity per governorate per year
- [Output Summary](.vscode/Egypt-weather-Analysis/output.md) — full analysis output
- [Temperature Analysis Code](.vscode/Egypt-weather-Analysis/temperature.py) — the analysis script

## Dataset

`Egypt_Weather_2000_2025.csv` holds monthly records with governorate, year, month, temperature, rainfall, and humidity.

## How to run

```bash
pip install -r requirements.txt
python .vscode/Egypt-weather-Analysis/temperature.py
```

Run it from the repository root so the script can find `Egypt_Weather_2000_2025.csv`. It prints the highest/lowest governorate for each measure, regenerates the result tables, and shows bar and line charts.

## Note

This repository also contains separate Python learning exercises (OOP practice, a library system, and small scripts) that are not part of the weather analysis.
