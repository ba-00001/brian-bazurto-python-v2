# Assignment 11 warm-up (optional) - Plotly wind data
import os

import plotly.express as px
import plotly.data as pldata

HERE = os.path.dirname(os.path.abspath(__file__))

# Task 1: load and look at the data
df = pldata.wind(return_type='pandas')
print(df.head(10))
print(df.tail(10))

# Task 2: strength is text like "0-1", "4-5", "6+". Cut everything from the
# "-" or "+" on, so each range becomes its lower bound, then make it a float.
df["strength"] = df["strength"].str.replace(r"[-+].*$", "", regex=True).astype(float)
print(df.dtypes)
print(df["strength"].unique())

# Task 3: interactive scatter, one color per direction
fig = px.scatter(
    df,
    x="strength",
    y="frequency",
    color="direction",
    title="Wind frequency by strength and direction",
    labels={"strength": "Strength (lower end of range)", "frequency": "Frequency", "direction": "Direction"},
)

# Task 4: save it, then open wind.html in a browser to check it.
# include_plotlyjs="cdn" keeps the file small (the full version was ~4.8 MB),
# the browser loads plotly.js from the CDN instead.
out = os.path.join(HERE, "wind.html")
fig.write_html(out, include_plotlyjs="cdn")
print("Saved wind.html")
