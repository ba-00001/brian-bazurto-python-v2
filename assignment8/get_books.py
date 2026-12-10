# Assignment 8 - scrape the first page of books.toscrape.com with Selenium

# Task 1: books.toscrape.com/robots.txt returns 404 Not Found, so there are no
# restrictions, and the site says it is built for scraping practice.

# Task 2 (DOM notes):
#   book listing -> <article class="product_pod">
#   title        -> <h3><a title="full title">short title...</a></h3>
#   price        -> <p class="price_color">
#   rating       -> <p class="star-rating Three">  (the word is in the class)

# Task 3
import json
import os

import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

URL = "https://books.toscrape.com/"
HERE = os.path.dirname(os.path.abspath(__file__))  # assignment8 folder

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

results = []

try:
    driver.get(URL)

    # tag name + class so we only get the book listings
    books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
    print("Books found:", len(books))

    for book in books:
        # full title is in the title attribute, the link text gets cut off
        title = book.find_element(By.CSS_SELECTOR, "h3 > a").get_attribute("title")
        price = book.find_element(By.CSS_SELECTOR, "p.price_color").text
        # class looks like "star-rating Three", keep the word that isn't star-rating
        classes = book.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class").split()
        rating = [c for c in classes if c != "star-rating"][0]

        results.append({"Title": title, "Price": price, "Rating": rating})
except Exception as e:
    print("Scraping failed:", type(e).__name__, e)
finally:
    driver.quit()

df = pd.DataFrame(results)
print(df)

# Task 4
df.to_csv(os.path.join(HERE, "get_books.csv"), index=False)

with open(os.path.join(HERE, "get_books.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(f"Wrote {len(results)} books to get_books.csv and get_books.json")
