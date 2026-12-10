# Assignment 11 — Plotly Warm-Up (optional)

[← Course index](../README.md)

Optional warm-up from week 11: load Plotly's wind dataset, turn `strength` into a number, and save an interactive scatter of strength vs. frequency colored by direction as `wind.html`.

## Submission hub — everything for this week

This README is the single link I submit for Week 11. Every deliverable is linked below, and the mindset response is at the bottom of this page.

| Deliverable | Link |
|---|---|
| **Pull request** (code + review) | [#17](https://github.com/ba-00001/brian-bazurto-python-v2/pull/17) |
| Warm-up folder | [assignment11/](https://github.com/ba-00001/brian-bazurto-python-v2/tree/assignment11/assignment11) |
| `wind.html` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment11/assignment11/wind.html) |
| `wind.py` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment11/assignment11/wind.py) |
| `wind_screenshot.png` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment11/assignment11/wind_screenshot.png) |
| Web scraping capstone — repository | [ctd-weather-scraping-capstone](https://github.com/ba-00001/ctd-weather-scraping-capstone) |
| Final pull request (Streamlit dashboard) | [ctd-weather-scraping-capstone#3](https://github.com/ba-00001/ctd-weather-scraping-capstone/pull/3) |
| Earlier capstone PRs | [#1 scraping + cleaning](https://github.com/ba-00001/ctd-weather-scraping-capstone/pull/1), [#2 database](https://github.com/ba-00001/ctd-weather-scraping-capstone/pull/2) |
| Capstone README (setup, screenshot) | [README](https://github.com/ba-00001/ctd-weather-scraping-capstone/blob/main/README.md) |
| AI review (AIRHub) | Passed, no revision needed (Dec 10, 2026) |
| Mindset response | [Managing Imposter Syndrome](#mindset-response--managing-imposter-syndrome) |
| Lesson page (CTD Learns) | [Week 11](https://classes.codethedream.org/course/python-100-v2/python-for-data-analysis-26.4?week=11&lesson=Advanced%20Data%20Visualization%20Techniques) |

## Files

| File | What it does | Task |
|------|--------------|------|
| [`wind.py`](wind.py) | Loads the data, prints first/last 10 rows, cleans `strength`, builds the scatter, writes `wind.html` | 1–4 |
| [`wind.html`](wind.html) | The interactive chart (hover, zoom, click legend entries to hide directions). Loads plotly.js from the CDN, so it needs internet to display | 4 |
| [`wind_screenshot.png`](wind_screenshot.png) | Screenshot of `wind.html` open in Chrome | 4 |

## How to run

```bash
pip install -r requirements.txt     # from the repo root, adds plotly
cd assignment11
python wind.py
# then open wind.html in a browser
```

## Sample output

```
  direction strength  frequency
0         N      0-1        0.5
1       NNE      0-1        0.6
2        NE      0-1        0.5
...
9       SSW      0-1        0.4
    direction strength  frequency
118        SE       6+       0.05
119       SSE       6+       0.05
...
127       NNW       6+       0.20
direction     object
strength     float64
frequency    float64
dtype: object
[0. 1. 2. 3. 4. 5. 6.]
Saved wind.html
```

## Notes

- **Task 1** — `df = pldata.wind(return_type='pandas')` (boilerplate as given), then `df.head(10)` and `df.tail(10)` printed. 128 rows: 16 directions x 8 strength ranges.
- **Task 2** — `strength` is text like `0-1`, `4-5`, `6+`. `str.replace(r"[-+].*$", "", regex=True)` cuts off everything from the `-` or `+`, then `.astype(float)`. So each range becomes its lower end (`0-1` -> 0.0, `6+` -> 6.0). The dataset has both `4-4` and `4-5`, so both end up as 4.0.
- **Task 3** — `px.scatter(df, x="strength", y="frequency", color="direction")` with a title and axis labels.
- **Task 4** — `fig.write_html("wind.html", include_plotlyjs="cdn")`. With the full plotly.js embedded the file was about 4.8 MB, with the CDN it's about 17 KB. Opened it in Chrome: 16 traces (one per direction) and the legend shows N through NNW.

![wind.html in Chrome](wind_screenshot.png)

## Requirements checklist

- [x] Wind data loaded with the given `plotly.express` / `plotly.data` lines
- [x] First and last 10 rows printed
- [x] `strength` converted to float with `str.replace()` + regex, then `astype(float)`
- [x] Interactive scatter of strength vs. frequency, colored by direction
- [x] Saved as `wind.html` and opened in a browser to check it works

## Mindset Response — Managing Imposter Syndrome

> “Feeling confident—or pretending you feel confident—is necessary to reach for opportunities.” — Sheryl Sandberg

**1. Have you every felt Imposter Syndrome yourself and, if you’re comfortable sharing, how did it manifest itself? What, if anything, has helped you mitigate these feelings?**

Yes. It shows up when I'm on the helping side: coaching at hackathons or being a CodePath Tech Fellow while I'm still a student taking classes like this one. Part of me thinks someone will notice I'm still learning the same things. What helps is remembering that being one step ahead is enough to help someone, and that saying “I don't know, let's find out” is normal. Finishing this course after falling behind also helps. Proof that I got it done beats the feeling.

**2. What do you think are some of the immediate or long-term effects of Imposter Syndrome if left unchecked?**

Right away: not asking questions, not applying for things, and overworking to hide that you're stuck. That's the same “going quiet” problem I wrote about last week. Long term: people pass on internships, jobs and leadership roles they'd be good at, burn out from trying to be perfect, and the field loses people who would have been good engineers, especially people from groups that are already underrepresented in tech.
