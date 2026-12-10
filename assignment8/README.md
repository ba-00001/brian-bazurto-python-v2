# Assignment 8 — Introduction to Web Scraping

[← Course index](../README.md)

Selenium scrapers for Books to Scrape (title, price, rating of the 20 books on the homepage) and the OWASP Top 10 (title + link), plus my notes on Wikipedia's robots.txt.

## Submission hub — everything for this week

This README is the single link I submit for Week 8. Every deliverable is linked below, and the mindset response is at the bottom of this page.

| Deliverable | Link |
|---|---|
| **Pull request** (code + review) | [#14](https://github.com/ba-00001/brian-bazurto-python-v2/pull/14) |
| Folder on branch `assignment8` | [assignment8/](https://github.com/ba-00001/brian-bazurto-python-v2/tree/assignment8/assignment8) |
| `challenges.txt` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment8/assignment8/challenges.txt) |
| `ethical_scraping.txt` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment8/assignment8/ethical_scraping.txt) |
| `get_books.csv` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment8/assignment8/get_books.csv) |
| `get_books.json` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment8/assignment8/get_books.json) |
| `get_books.py` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment8/assignment8/get_books.py) |
| `owasp_top_10.csv` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment8/assignment8/owasp_top_10.csv) |
| `owasp_top_10.py` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment8/assignment8/owasp_top_10.py) |
| Web scraping capstone — pull request (scraping + cleaning) | [ctd-weather-scraping-capstone#1](https://github.com/ba-00001/ctd-weather-scraping-capstone/pull/1) |
| Web scraping capstone — repository | [ctd-weather-scraping-capstone](https://github.com/ba-00001/ctd-weather-scraping-capstone) |
| Kaggle capstone, final — Kaggle (public) | [ctd-python-data-pipeline](https://www.kaggle.com/code/acerpc/ctd-python-data-pipeline) |
| Kaggle capstone, final — Colab copy (public) | [Open in Colab](https://colab.research.google.com/drive/1MGrfPSqD2yLZY86RXmLpCQTX4MDXH3wu) |
| Kaggle capstone — notebook source + README | [final-project/](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment8/final-project/README.md) |
| AI review (AIRHub) | Passed, no revision needed (Dec 10, 2026) |
| Mindset response | [Information Literacy](#mindset-response--information-literacy) |
| Lesson page (CTD Learns) | [Week 8](https://classes.codethedream.org/course/python-100-v2/python-for-data-analysis-26.4?week=8&lesson=Intro%20to%20Web%20Scraping) |

## Files

| File | What it does | Task |
|------|--------------|------|
| [`get_books.py`](get_books.py) | Scrapes the Books to Scrape homepage with Selenium, builds `results` (list of dicts), prints a DataFrame, writes the CSV and JSON. My Task 1 and Task 2 notes are in the comments at the top | 1–4 |
| [`get_books.csv`](get_books.csv) | Output: `Title,Price,Rating`, 20 rows | 4 |
| [`get_books.json`](get_books.json) | Output: the `results` list as JSON | 4 |
| [`ethical_scraping.txt`](ethical_scraping.txt) | Answers about the live `en.wikipedia.org/robots.txt` | 5 |
| [`owasp_top_10.py`](owasp_top_10.py) | Scrapes the OWASP Top 10 titles and links with `By.XPATH`, prints the list, writes the CSV | 6 |
| [`owasp_top_10.csv`](owasp_top_10.csv) | Output: `title,href`, 10 rows | 6 |
| [`challenges.txt`](challenges.txt) | Problems I hit and how I fixed them | 6 |

## How to run

```bash
pip install -r requirements.txt     # from the repo root, adds selenium + webdriver-manager
cd assignment8
python get_books.py
python owasp_top_10.py
```

Both scripts run Chrome headless with a normal browser user-agent. `webdriver_manager` downloads the chromedriver that matches your installed Chrome. Output files are written next to the scripts.

## Sample output

`python get_books.py` (Dec 10, 2026):

```
Books found: 20
                                                Title   Price Rating
0                                A Light in the Attic  £51.77  Three
1                                  Tipping the Velvet  £53.74    One
2                                          Soumission  £50.10    One
3                                       Sharp Objects  £47.82   Four
4               Sapiens: A Brief History of Humankind  £54.23   Five
...
18                       Libertarianism for Beginners  £51.33    Two
19                            It's Only the Himalayas  £45.17    Two
Wrote 20 books to get_books.csv and get_books.json
```

The DataFrame print cuts long titles, but the CSV and JSON have the full titles (for example `The Dirty Little Secrets of Getting Your Dream Job`).

`python owasp_top_10.py`:

```
Top 10 not on project page, following: OWASP Top 10 2025 -> https://owasp.org/Top10/2025/
[{'title': 'A01:2025 - Broken Access Control', 'href': 'https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/'}, ...]
A01:2025 - Broken Access Control | https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/
A02:2025 - Security Misconfiguration | https://top10.owasp.org/2025/A02_2025-Security_Misconfiguration/
A03:2025 - Software Supply Chain Failures | https://top10.owasp.org/2025/A03_2025-Software_Supply_Chain_Failures/
A04:2025 - Cryptographic Failures | https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/
A05:2025 - Injection | https://top10.owasp.org/2025/A05_2025-Injection/
A06:2025 - Insecure Design | https://top10.owasp.org/2025/A06_2025-Insecure_Design/
A07:2025 - Authentication Failures | https://top10.owasp.org/2025/A07_2025-Authentication_Failures/
A08:2025 - Software or Data Integrity Failures | https://top10.owasp.org/2025/A08_2025-Software_or_Data_Integrity_Failures/
A09:2025 - Security Logging and Alerting Failures | https://top10.owasp.org/2025/A09_2025-Security_Logging_and_Alerting_Failures/
A10:2025 - Mishandling of Exceptional Conditions | https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/
Wrote 10 rows to owasp_top_10.csv
```

## Notes

- **Task 1** — `books.toscrape.com/robots.txt` returns 404 Not Found, so there are no restrictions, and the site is built for scraping practice. `durhamcounty.bibliocommons.com/robots.txt` has `User-agent: *` / `Disallow: /`, so nothing there can be scraped. Noted at the top of `get_books.py`.
- **Task 2** — Each book is an `article` with class `product_pod`. Title is the `title` attribute of the `a` inside the `h3`. Price is `p.price_color`. Rating is the second word of the `p.star-rating` class (`star-rating Three`).
- **Task 3** — `find_elements(By.CSS_SELECTOR, "article.product_pod")` (tag + class) returns 20 elements. Each one becomes `{"Title", "Price", "Rating"}` appended to `results`, then `pd.DataFrame(results)` is printed.
- **Task 4** — `df.to_csv("get_books.csv", index=False)` and `json.dump(results, ...)` to `get_books.json`.
- **Task 5** — `ethical_scraping.txt`: blocked paths for everyone (`/w/`, `/api/`, `/trap/`, `Special:` pages, deletion and admin discussion pages), 33 user agents with their own rules (30 fully blocked, 2 Wikipedia bots allowed, SemrushBot with `Crawl-delay: 5`), and why robots.txt matters.
- **Task 6** — The OWASP project page no longer lists the 10 risks, it links to the current list. The script tries the project page first, then follows the "OWASP Top 10 2025" link (XPath) and collects the 10 entries with XPath. Sidebar duplicates are skipped. Written to `owasp_top_10.csv`.
- **Optional pagination** — Not done.

## Requirements checklist

- [x] Task 1 — checked `books.toscrape.com/robots.txt` (404, no rules) and the Durham County Library one (`Disallow: /`)
- [x] Task 2 — `article.product_pod`, `h3 > a` title attribute, `p.price_color`, `p.star-rating` class
- [x] Task 3 — `get_books.py` imports from `selenium` and `webdriver_manager`, plus `pandas` and `json`
- [x] Task 3 — loads `https://books.toscrape.com/`, finds the `article` elements by tag + class (20 found)
- [x] Task 3 — full title from `get_attribute('title')`, price text, rating word pulled from the class
- [x] Task 3 — dicts with keys `Title`, `Price`, `Rating` appended to a list named `results`
- [x] Task 3 — DataFrame built from `results` and printed
- [x] Task 4 — `get_books.csv` written in `assignment8/` (header + 20 rows)
- [x] Task 4 — `get_books.json` written in `assignment8/`, valid JSON list of objects
- [x] Task 5 — `ethical_scraping.txt` with restricted sections, user-agent rules, and why sites use robots.txt (from the live file)
- [x] Task 6 — `owasp_top_10.py` uses Selenium and `By.XPATH`
- [x] Task 6 — list of 10 dicts (`title`, `href`) printed and written to `owasp_top_10.csv`
- [x] Task 6 — `challenges.txt`
- [x] Each task marked with a `# Task N` comment
- [ ] Optional — pagination through all 50 pages (skipped)

## Mindset Response — Information Literacy

> “Without data, you’re just another person with an opinion.” — W. Edwards Deming

**1. When was a time you got wrong information or an artificial intelligence tool has given you bad/weird answers? Share about that experience here.**

Two that stuck with me. Last class the restcountries API I was told to use returned HTTP 200 with no data, only a deprecation message, so the docs and tutorials I found were out of date. This term, for a final project in another class, an AI tool wrote that a dataset was “collected around 2008”. It sounded right and it had no source. I had to go back and change it everywhere to say what we actually know: it's an older snapshot with no sale dates. Even this week's assignment changed because a library site updated its robots.txt, so instructions that were correct a few months ago weren't anymore.

**2. What are some ‘clues’ that you use to help you assess whether a resource or AI is accurate/trustworthy/up-to-date or not?**

I check the date and the version first. Is it for my Python, pandas or Selenium version? Selenium changed a lot between 3 and 4. I start with the official docs and use blogs to fill gaps. With AI, I get suspicious when it's very specific with no source (exact years, numbers, function arguments), and I ask where it came from or check it myself. Running a small piece of code is the fastest test. If the output doesn't match what the source promised, the source is wrong or old. For data, I look at the data before trusting anyone's description of it.
