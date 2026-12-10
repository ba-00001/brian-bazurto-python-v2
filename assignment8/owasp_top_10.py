# Assignment 8 - Task 6: scrape the OWASP Top 10 titles and links with XPath
import csv
import os

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

URL = "https://owasp.org/www-project-top-ten/"
HERE = os.path.dirname(os.path.abspath(__file__))

# Entries look like "A01:2025 - Broken Access Control". The ':20' part skips the
# sidebar links, which say "A01 Broken Access Control" with no year.
TOP10_XPATH = (
    "//a[(starts-with(normalize-space(.), 'A0') or starts-with(normalize-space(.), 'A10'))"
    " and contains(normalize-space(.), ':20')]"
)
# link to the newest list on the project page
LATEST_XPATH = "//a[starts-with(normalize-space(.), 'OWASP Top 10 20')]"

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

top_10 = []

try:
    # Task 6
    driver.get(URL)
    links = driver.find_elements(By.XPATH, TOP10_XPATH)

    # The redesigned project page doesn't list the 10 risks anymore, it links
    # to the current list instead. Follow that link and look there.
    if len(links) < 10:
        latest = driver.find_element(By.XPATH, LATEST_XPATH)
        print("Top 10 not on project page, following:", latest.text, "->", latest.get_attribute("href"))
        driver.get(latest.get_attribute("href"))
        try:
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, TOP10_XPATH)))
        except TimeoutException:
            pass
        links = driver.find_elements(By.XPATH, TOP10_XPATH)

    seen = set()
    for link in links:
        title = link.text.strip()
        href = link.get_attribute("href")  # Selenium gives the full URL
        if href in seen:
            continue
        seen.add(href)
        top_10.append({"title": title, "href": href})
        if len(top_10) == 10:
            break
except Exception as e:
    print("Scraping failed:", type(e).__name__, e)
finally:
    driver.quit()

print(top_10)
for item in top_10:
    print(item["title"], "|", item["href"])

with open(os.path.join(HERE, "owasp_top_10.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "href"])
    writer.writeheader()
    writer.writerows(top_10)

print(f"Wrote {len(top_10)} rows to owasp_top_10.csv")
