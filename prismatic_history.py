from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time

# target URL
url = "https://www.pricecharting.com/game/pokemon-prismatic-evolutions/espeon-ex-155#completed-auctions-manual-only"

# configure selenium (headless mode)
options = Options()
options.add_argument("--headless=new")  # remove if you want to see browser
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(), options=options)

# open page and wait for JS to load
driver.get(url)
time.sleep(5)  # wait a few seconds for the auctions table to render

# parse HTML
soup = BeautifulSoup(driver.page_source, "html.parser")
driver.quit()

# find the completed auction table
grade_table = soup.find("div", class_="completed-auctions-manual-only")
table = grade_table.find("table", class_="hoverable-rows sortable")
if not table:
    print("⚠️ Could not find completed auctions table.")
else:
    rows = table.find("tbody").find_all("tr")
    print(f"✅ Found {len(rows)} auction records.\n")

    for row in rows:
        date = row.find("td", class_="date").text.strip() if row.find("td", class_="date") else "N/A"
        price_tag = row.find("span", class_="js-price")
        price = price_tag.text.strip() if price_tag else "N/A"
        print(f"{date} — {price}")
