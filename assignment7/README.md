# Assignment 7 — Introduction to Data Visualization

[← Course index](../README.md)

Kaggle notebook `CTD_Assignment_7`: Matplotlib and Seaborn charts on Alex Teboul's Diabetes Health Indicators data (histogram, line plot, correlation heat maps, pair plots), plus Week 7 visualizations added to my Global Superstore capstone.

## Submission hub — everything for this week

This README is the single link I submit for Week 7. Every deliverable is linked below, and the mindset response is at the bottom of this page.

| Deliverable | Link |
|---|---|
| **Pull request** (code + review) | [#13](https://github.com/ba-00001/brian-bazurto-python-v2/pull/13) |
| Folder on branch `assignment7` | [assignment7/](https://github.com/ba-00001/brian-bazurto-python-v2/tree/assignment7/assignment7) |
| `CTD_Assignment_7.ipynb` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment7/assignment7/CTD_Assignment_7.ipynb) |
| `CTD_Assignment_7_Colab.ipynb` | [view](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment7/assignment7/CTD_Assignment_7_Colab.ipynb) |
| Kaggle notebook (public, run with outputs) | [ctd-assignment-7](https://www.kaggle.com/code/acerpc/ctd-assignment-7) |
| Colab copy (same code, public) | [Open in Colab](https://colab.research.google.com/drive/1ktYfk70oqnWD5eTU39JIO9MniOcywcTa) |
| Capstone / final project — Kaggle (public) | [ctd-python-data-pipeline](https://www.kaggle.com/code/acerpc/ctd-python-data-pipeline) |
| Capstone — Colab copy (public) | [Open in Colab](https://colab.research.google.com/drive/1MGrfPSqD2yLZY86RXmLpCQTX4MDXH3wu) |
| Capstone — notebook source + README | [final-project/](https://github.com/ba-00001/brian-bazurto-python-v2/blob/assignment7/final-project/README.md) |
| AI review (AIRHub) | Passed, no revision needed (Dec 10, 2026) |
| Mindset response | [Accessibility](#mindset-response--accessibility) |
| Lesson page (CTD Learns) | [Week 7](https://classes.codethedream.org/course/python-100-v2/python-for-data-analysis-26.4?week=7&lesson=Intro%20to%20Data%20Visualization) |

## Files

| File | What it does | Task |
|------|--------------|------|
| [`CTD_Assignment_7.ipynb`](CTD_Assignment_7.ipynb) | Notebook source imported into Kaggle. Outputs are cleared here; the run with outputs is the Kaggle notebook linked above | 1–7 |
| [`CTD_Assignment_7_Colab.ipynb`](CTD_Assignment_7_Colab.ipynb) | Same notebook for Google Colab: the first cell downloads the dataset with `kagglehub` into `/content/kaggle_input` | all |
| [`../final-project/`](../final-project/README.md) | Capstone notebook (Global Superstore) with the Week 7 charts, conclusions and limitations | 8 |

The notebook reads the data from `/kaggle/input` (it falls back to a local `./data/` folder, which is git-ignored, for offline runs).

## How to run

The notebook runs on Kaggle:

1. Kaggle → **Create** → **Notebook** → **File** → **Import Notebook** → upload `CTD_Assignment_7.ipynb`. Rename it `CTD_Assignment_7` if needed.
2. Right sidebar → **Add Input** → **Datasets** → search "Diabetes Health Indicators Dataset" and add the one by **Alex Teboul**.
3. **Run All**. The first cell lists every file under `/kaggle/input`, and the loader picks the file with `diabetes_012` in its name.
4. **Save Version** (quick save, defaults).
5. **Share** → **Public**, **Allow comments** on.

## Sample output

From the Kaggle run (Tasks 2, 4 and 7):

```
Shape: (253680, 22)
Diabetes_012 values: {0.0: 213703, 1.0: 4631, 2.0: 35346}

       GenHlth    Health
Age
1.0   2.159825  2.840175
2.0   2.167807  2.832193
...
12.0  2.716708  2.283292
13.0  2.820941  2.179059

BMI Quantile   share with diabetes
1     0.046
2     0.058
3     0.080
...
9     0.243
10    0.314
```

## Notes

- **Task 1** — Markdown note on the columns I need: `Diabetes_012` is 0/1/2 (no diabetes, prediabetes, diabetes), `Age` is 13 buckets, not years, `GenHlth` goes 1–5 with 5 the worst, `PhysHlth` is bad-health days in the last month.
- **Task 2** — `diabetes_012_health_indicators_BRFSS2015.csv` read into `diabetes` (253,680 rows × 22 columns), `head()` printed.
- **Task 3** — Matplotlib histogram of `Age`, one bar per bucket, titled, axes labeled Age / Count.
- **Task 4** — `health_by_age = diabetes.groupby('Age').agg({'GenHlth': 'mean'})`, `Health = 5 - GenHlth`, `sort_index()`, line plot of Health by age. Health drops from 2.84 in the youngest bucket to 2.18 in the oldest.
- **Task 5** — `diabetes_corr = diabetes.corr()` as a Seaborn heat map (crowded on purpose).
- **Task 6** — `diabetes_corr_subset` with `Diabetes_012`, `HeartDiseaseorAttack`, `GenHlth`; sorted descending on `Diabetes_012`, heat maps of the first and last 10 rows; then the same on `GenHlth`. Markdown 6.6: general health (0.30), high blood pressure (0.27), BMI (0.22), difficulty walking (0.22) and high cholesterol (0.21) go with diabetes the most; income (−0.17), education (−0.13) and physical activity (−0.12) go the other way.
- **Task 7** — Pair plot of `BMI` and `Age` with `hue="Diabetes_012"`, then `pd.qcut(diabetes["BMI"], 10)` stored as a `BMI Quantile` column (1–10) and the same plot with deciles. The share with diabetes goes from 4.6% in the lowest BMI decile to 31.4% in the highest.
- **Task 8** — Capstone Week 7: six chart types (bar, box, heat map, line, scatter, histogram), each with a short explanation, then conclusions, limitations and reproducibility. See [`final-project/README.md`](../final-project/README.md).

## Requirements checklist

- [x] Notebook named `CTD_Assignment_7`, default Kaggle first cell kept, a markdown cell before each task
- [x] Task 1 — column meanings written down
- [x] Task 2 — file with `diabetes_012` in the name loaded into `diabetes`, first 5 rows printed
- [x] Task 3 — Matplotlib histogram of `Age` with title and axis labels
- [x] Task 4 — `health_by_age` by `groupby` mean of `GenHlth`, `Health = 5 - GenHlth`, `sort_index()`, line plot with title and labels
- [x] Task 5 — `diabetes_corr` heat map with Seaborn
- [x] Task 6 — `diabetes_corr_subset` with the three columns, sorted on `Diabetes_012` and on `GenHlth`, four titled heat maps, markdown on the main factors
- [x] Task 7 — pair plot with `hue="Diabetes_012"`, `qcut` into 10 BMI quantiles, second pair plot, both titled
- [x] Task 8 — 3+ different chart types with explanations added to the capstone
- [x] Notebook ran start to finish with no errors on a local copy of the same dataset
- [ ] Saved and shared Public on Kaggle with comments on (done on Kaggle)

## Mindset Response — Accessibility

> “The power of the Web is in its universality.” — Tim Berners-Lee

**1. When you've had limited or no access to something, what did you do? If you weren't able to access something you needed, how did this impact your life?**

Last class I wrote about slow, unreliable internet and how I reorganized around it. That's still true, but this class gave me a newer example. My new Kaggle account had internet turned off until phone verification, so pip installs failed inside the notebook, and Kaggle also wouldn't let me share notebooks publicly. I worked around it: a difflib fallback where I couldn't install a package, then Colab copies so reviewers could see my work. Then the review bot only accepted GitHub, Kaggle or course links, so the Colab links got rejected. Everything technically worked and I still couldn't get my work in front of the person who needed it. It cost me days, and it's part of why I fell behind.

**2. Now that you've read about accessibility, and hopefully considered some of the challenges others face using the internet, are there things you can/will do differently in your current/future project(s)? Give examples.**

Last time my examples were CLI output and transcripts for audio. This week it's charts, since that's what I'm building now. I won't use red vs. green to carry meaning, and I'll pick colorblind-safe palettes. Every chart gets a title and axis labels that say what is being measured, and the finding goes in a sentence under the chart, so it isn't only in the colors. For the Streamlit dashboard in the web scraping capstone: real labels on every filter, nothing important hidden in hover tooltips only, and text that still makes sense if the chart doesn't load. I also want to run the deployed page through WAVE instead of trusting my own eyes.
