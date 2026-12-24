# International Football Analytics

An end-to-end football data analytics project exploring international football matches, goalscorers, and penalty shootouts using Python, PostgreSQL, and Power BI.

## Project Overview

This project analyzes historical international football data to identify trends in match results, team performance, goal scoring, and penalty shootouts.

The goal is to build a complete analytics pipeline, from raw data collection and transformation to data modeling and interactive reporting.

## Technologies Used

- **Python** – Data cleaning, transformation, and validation
- **Pandas** – Data manipulation
- **PostgreSQL** – Database storage
- **Power BI** – Data modeling and visualization
- **Git & GitHub** – Version control

## Data Sources

Data is sourced from the [International Football Results Dataset](https://github.com/martj42/international_results).

The project uses four datasets:

| Dataset | Description |
|---|---|
| results.csv | International match results |
| goalscorers.csv | Match goalscorer information |
| shootouts.csv | Penalty shootout results |
| former_names.csv | Historical team names |

## Project Structure

```text
football_analytics/
│
├── data/
│   ├── results.csv
│   ├── goalscorers.csv
│   ├── shootouts.csv
│   └── former_names.csv
│
├── transformed/
│   ├── transform_results.py
│   ├── transform_goalscorers.py
│   ├── transform_shootouts.py
│   ├── validate_results.py
│   ├── validate_goalscorers.py
│   ├── validate_shootouts.py
│   ├── results_powerbi.csv
│   ├── goalscorers_powerbi.csv
│   └── shootouts_powerbi.csv
│
├── download_data.py
├── inspect_data.py
└── prepare_powerbi.py
```

## Data Transformation

Python scripts were developed to clean and prepare the datasets.

### Match Results
- Created total goals and goal difference.
- Classified matches as home wins, away wins, or draws.
- Extracted year and decade.
- Identified winning teams.

### Goalscorers
- Created goal classifications: regular goals, own goals, and penalties.
- Extracted year and decade.
- Examined missing values and duplicate records.

### Penalty Shootouts
- Identified winning and losing teams.
- Extracted year and decade.
- Validated missing values and duplicate records.

## Data Validation

Validation scripts were created to examine:
- Missing values
- Duplicate records
- Date ranges
- Match result distributions
- Data consistency

Some source-data quality issues remain documented rather than being silently removed.

## Power BI

The three transformed datasets are prepared for Power BI using a shared `MatchKey`.

The planned data model uses a central Match table connected to:
- Football Results
- Goalscorers
- Shootouts

Planned report sections:
- Global Overview
- Team Performance
- Tournament Analysis
- Historical Analysis

## Project Status

**Currently in development.**

Data collection, transformation, validation, and Power BI dataset preparation have been completed. Power BI data modeling and dashboard development are ongoing.

## Author

**Sadiq Amin**

GitHub: [@sadiqamin324](https://github.com/sadiqamin324)
