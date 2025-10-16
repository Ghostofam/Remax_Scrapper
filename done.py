import time, json
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import selenium.webdriver.remote.remote_connection as rc

rc.DEFAULT_TIMEOUT = 300

# --- CONFIG ---
options = uc.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = uc.Chrome(options=options)
wait = WebDriverWait(driver, 20)

# --- USER INPUT ---
location = input("Enter a location to search for homes: ").strip()
num_pages = int(input("How many pages do you want to scrape? ").strip())

# --- OPEN SITE ---
driver.get("https://www.remax.com/")

# --- SEARCH LOCATION ---
search_box = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@data-testid='quicksearch-input']")))
search_box.click()
search_box.clear()
search_box.send_keys(location)
time.sleep(2)

try:
    suggestion = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//ul[@data-testid='quicksearch-suggestions-list']//li[1]"))
    )
    suggestion.click()
    print(f"Selected suggestion for: {location}")
    apply_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Apply']"))
    )
    driver.execute_script("arguments[0].click();", apply_btn)
except TimeoutException:
    search_box.send_keys("\n")
    print(f"Pressed Enter for: {location}")

time.sleep(5)

# --- SCRAPE PROPERTY LINKS ---
all_links = []
for page in range(num_pages):
    print(f"Scraping page {page+1}...")

    # Scroll through the listings to load all
    prev = -1
    while True:
        driver.execute_script("window.scrollBy(0, 1500);")
        time.sleep(1.5)
        cards = driver.find_elements(By.XPATH, "//a[@data-testid='property-card-link']")
        if len(cards) == prev:
            break
        prev = len(cards)

    # Extract property URLs
    listings = driver.find_elements(By.XPATH, "//ul[@data-testid='d-search-results-listing-cards']//a[@data-testid='d-listing-card-address-link']")
    for a in listings:
        href = a.get_attribute("href")
        if href and href.startswith("http"):
            all_links.append(href)
    print(f"Collected {len(all_links)} links so far.")

    # Move to next page if available
    try:
        next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@data-testid='d-button-text' and text()='Next']")))
        driver.execute_script("arguments[0].click();", next_btn)
        time.sleep(3)
    except TimeoutException:
        print("No more pages found.")
        break

# Save links
with open("remax_links.json", "w") as f:
    json.dump(all_links, f, indent=2)
print(f"Saved {len(all_links)} property links to remax_links.json")

# --- SCRAPE PROPERTY DETAILS ---
def scrape_property(driver):
    def safe_find(xpath):
        try:
            return driver.find_element(By.XPATH, xpath).text.strip()
        except:
            return None

    return {
        "url": driver.current_url,
        "address": safe_find("//header[@data-testid='d-listing-header']//h1"),
        "price": safe_find("//p[@data-testid='d-listing-header-price']"),
        "beds": safe_find("//p[contains(.,'Beds')]/span"),
        "baths": safe_find("//p[contains(.,'Baths')]/span"),
        "sqft": safe_find("//p[contains(.,'Sq Ft')]/span"),
        "status": safe_find("//p[contains(.,'Status')]"),
        "mls": safe_find("//p[contains(.,'MLS#')]")
    }

# Open multiple tabs for faster parallel scraping
tab_count = 5
driver.get("about:blank")
for _ in range(tab_count - 1):
    driver.execute_script("window.open('about:blank','_blank');")
tabs = driver.window_handles
results = []
url_index = 0

while url_index < len(all_links):
    for handle in tabs:
        driver.switch_to.window(handle)
        if url_index >= len(all_links):
            break
        target_url = all_links[url_index]
        try:
            driver.get(target_url)
            time.sleep(3)
        except Exception as e:
            print(f"Retrying {target_url}: {e}")
            time.sleep(5)
        url_index += 1

    for handle in tabs:
        driver.switch_to.window(handle)
        if driver.current_url == "about:blank":
            continue
        try:
            data = scrape_property(driver)
            results.append(data)
            print(f"[{len(results)}/{len(all_links)}] Scraped {driver.current_url}")
        except Exception as e:
            print(f"Failed to scrape {driver.current_url}: {e}")
        driver.get("about:blank")

# Save all scraped data
with open("remax_data.json", "w") as f:
    json.dump(results, f, indent=2)

print(f"\n✅ Scraped {len(results)} properties. Data saved to remax_data.json")
driver.quit()
