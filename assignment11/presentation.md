# Final Project Presentation — Weather Around The World

[← Week 11 README](README.md)

**Presentation video:** not recorded. The recording is optional this term and not graded, so I'm submitting the project itself. If I record one later, the YouTube link goes on this page.

**Project:** [ctd-weather-scraping-capstone](https://github.com/ba-00001/ctd-weather-scraping-capstone) · final pull request: [#3](https://github.com/ba-00001/ctd-weather-scraping-capstone/pull/3)

## What the demo would show

1. **Scraping** — `scraper/scrape_weather.py` opens the timeanddate.com world weather page and the six continent pages with Selenium (headless Chrome), one load each, 5 seconds apart, and saves the raw tables to `data/raw/`.
2. **Cleaning** — `cleaning/clean_weather.py` prints the data before and after: "Not available" becomes missing, 9 cities with no weather are dropped (620 → 611), a 148 mph wind reading is treated as bad data, and temperatures get numeric °C and °F columns.
3. **Database** — `database/load_db.py` loads every CSV into its own SQLite table; `database/query_db.py` answers questions from the command line (hottest, coldest, by continent, cleaning report with a LEFT JOIN).
4. **Dashboard** — `streamlit run dashboard/streamlit_app.py`: sidebar filters (°C/°F, continents, temperature range, sky, big cities only, top N) drive 5 Plotly charts and the data table.

![Dashboard screenshot](capstone_dashboard.png)
