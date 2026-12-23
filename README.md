# Italian Electricity Price Pipeline

A batch ETL pipeline that pulls day-ahead electricity prices for the Northern Italy bidding zone (IT-North), cleans them with Python, and loads them into PostgreSQL running in Docker.

## What it does

1. **Extract:** calls the Energy-Charts API for day-ahead prices in a chosen date range and saves the raw response.
2. **Transform:** turns the response into a clean table with UTC timestamps and prices in EUR/MWh.
3. **Load:** creates the table if it does not exist and inserts the rows into PostgreSQL. Re-running the pipeline does not create duplicates.

```
Energy-Charts API  ->  extract  ->  transform  ->  load  ->  PostgreSQL (Docker)
```

A small `main.py` runs the three steps in order and stops if one of them fails.

## Data source

Prices come from the [Energy-Charts API](https://api.energy-charts.info) (Fraunhofer ISE). The Energy-Charts license requires attribution to Energy-Charts.info as the source. Zone prices for IT-North are published under the CC BY 4.0 license via SMARD (Bundesnetzagentur). The public API has rate limits, so raw responses are saved and not re-requested unnecessarily.

## Tech stack

- Python 3 with `requests`, `pandas`, `psycopg`, `python-dotenv`
- PostgreSQL 16 in Docker (Docker Compose)
- `pytest` for tests

## Database design

Table `raw_prices`:

| Column | Type | Description |
|---|---|---|
| `bidding_zone` | TEXT | Bidding zone, for example `IT-North` |
| `ts_utc` | TIMESTAMPTZ | Start of the price interval, in UTC |
| `price_eur_mwh` | NUMERIC(10,2) | Day-ahead price in EUR/MWh (can be NULL if the source has no value) |

The primary key is `(bidding_zone, ts_utc)`. Together with `ON CONFLICT DO NOTHING` on insert, this makes the load safe to repeat: running the pipeline twice leaves the same rows in the table.

## Design decisions

- **UTC everywhere.** All timestamps are stored in UTC so that data from different sources can be joined later without time-zone errors.
- **Time resolution.** Daily time frame
- **Credentials in `.env`.** The same file feeds Docker Compose and the Python code. It is excluded from Git.
- **Separate steps.** Extract, transform and load are separate modules so each one can be tested on its own.

## Tests
So I tested if the connection to the API was working and also if the data pulling was also working, I tested that the data was stored in a DataFrame well and also with now missing values when loading it in my docker Postgresql database

Run them with `pytest` while the database container is running.

## Limitations
- Since my knowledge if limited in both Docker, Postgresql and unit testing  I couldn't experiment and touch on deeper stuff in those tech stacks. 

## Credits

Data: Energy-Charts.info (Fraunhofer ISE), with IT-North prices originating from Bundesnetzagentur | SMARD.de, CC BY 4.0.
