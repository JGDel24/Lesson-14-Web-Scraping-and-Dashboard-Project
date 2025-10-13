from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import os
from datetime import datetime

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

def create_driver(headless=False):
    options = Options()
    if headless:
        options.add_argument("--headless")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64)")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver

def parse_event_card(card):
    try:
        year = card.find_element(By.CSS_SELECTOR, ".event-year").text.strip()
    except:
        year = "N/A"
    try:
        title = card.find_element(By.CSS_SELECTOR, ".event-title").text.strip()
    except:
        title = "N/A"
    try:
        description = card.find_element(By.CSS_SELECTOR, ".event-description").text.strip()
    except:
        description = "N/A"
    return {"Year": year, "Event": title, "Description": description}

def scrape_page(driver):
    try:
        cards = driver.find_elements(By.CSS_SELECTOR, ".event-card")
    except:
        print("[!] No event cards found on this page")
        return []

    data = []
    for card in cards:
        try:
            data.append(parse_event_card(card))
        except:
            continue
    return data

def scrape_all_pages(driver, start_url, max_pages=10, pause=3):
    all_data = []
    driver.get(start_url)
    time.sleep(pause)
    page_count = 0

    while True:
        page_count += 1
        print(f"[+] Scraping page {page_count} — {driver.current_url}")

        data = scrape_page(driver)
        all_data.extend(data)

        if page_count >= max_pages:
            print("[!] Reached max_pages limit; stopping.")
            break

        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, "a[rel='next']")
            driver.execute_script("arguments[0].scrollIntoView(true);", next_btn)
            time.sleep(0.5)
            next_btn.click()
            time.sleep(pause)
        except:
            print("[i] No next button found — finished scraping.")
            break

    return all_data

def save_to_csv(data, filename=None):
    if filename is None:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(DATA_DIR, f"mlb_history_{ts}.csv")
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"[+] Saved {len(df)} records to {filename}")
    return filename

if __name__ == "__main__":
    start_url = "https://www.mlb.com/history"
    driver = create_driver(headless=False)
    try:
        data = scrape_all_pages(driver, start_url)
        if data:
            save_to_csv(data)
        else:
            print("[!] No data scraped.")
    finally:
        driver.quit()
