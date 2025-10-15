import time, json
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException
import selenium.webdriver.remote.remote_connection as rc
rc.DEFAULT_TIMEOUT = 300

# --- CONFIG ---
options = uc.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = uc.Chrome(options=options)
wait = WebDriverWait(driver, 20)

location = input("Enter a location to search for homes: ").strip()
num_pages = int(input("How many pages do you want to scrape? ").strip())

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
    search_box.send_keys(Keys.RETURN)
    print(f"Pressed Enter for: {location}")

time.sleep(3)

# --- DYNAMIC FILTER HANDLING ---

def apply_filter(label_text, callback):
    """Utility: Check if filter exists and apply function if yes."""
    try:
        filter_btn = wait.until(EC.element_to_be_clickable((By.XPATH, f"//span[text()='{label_text}']")))
        print(f"{label_text} filter found.")
        callback(filter_btn)
    except TimeoutException:
        print(f"{label_text} filter not found, skipping.")

# Property type filter
apply_filter("For Sale", lambda btn: driver.execute_script("arguments[0].click();", btn))  # just checks if visible
apply_filter("For Rent", lambda btn: driver.execute_script("arguments[0].click();", btn))  # same

# --- Home Type ---
def handle_home_type(btn):
    driver.execute_script("arguments[0].click();", btn)
    time.sleep(2)
    home_type = input("Enter Home Type (House, Townhouse, Condo, Mobile, Multi-Family, Land, Farm): ").strip().lower()
    home_type_map = {
        "house": "House",
        "townhouse": "Townhouse",
        "condo": "Condo",
        "mobile": "Mobile",
        "multi-family": "Multi-Family",
        "land": "Land",
        "farm": "Farm"
    }
    if home_type in home_type_map:
        try:
            option = wait.until(EC.element_to_be_clickable((By.XPATH, f"//span[@class='d-checkbox-label' and text()='{home_type_map[home_type]}']")))
            driver.execute_script("arguments[0].click();", option)
            print(f"Applied home type filter: {home_type_map[home_type]}")
        except TimeoutException:
            print("Home type option not found.")
    apply_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Apply']")))
    driver.execute_script("arguments[0].click();", apply_btn)

apply_filter("Home Type", handle_home_type)

# --- Price Filter ---
def handle_price(btn):
    driver.execute_script("arguments[0].click();", btn)
    time.sleep(1)
    min_price = input("Enter minimum price (e.g. 200000): ").strip()
    max_price = input("Enter maximum price (e.g. 800000): ").strip()
    try:
        min_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='price-range-min']")))
        max_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='price-range-max']")))
        min_input.clear(); max_input.clear()
        min_input.send_keys(min_price)
        max_input.send_keys(max_price)
        apply_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Apply']")))
        driver.execute_script("arguments[0].click();", apply_btn)
        print(f"Applied price filter: {min_price}-{max_price}")
    except TimeoutException:
        print("Price input not found.")

apply_filter("Price", handle_price)

# --- Bed & Bath Filter ---
def handle_bed_bath(btn):
    driver.execute_script("arguments[0].click();", btn)
    time.sleep(2)
    min_beds = input("Enter minimum bedrooms (Any, 1, 2, 3, 4): ").strip().lower()
    min_baths = input("Enter minimum bathrooms (Any, 1, 2, 3, 4): ").strip().lower()
    bed_value = "undefined" if min_beds == "any" else min_beds
    bath_value = "undefined" if min_baths == "any" else min_baths
    try:
        bed_xpath = f"//label[@for='minBedsFilter-{bed_value}']/span"
        bath_xpath = f"//label[@for='minBathsFilter-{bath_value}']/span"
        driver.execute_script("arguments[0].click();", wait.until(EC.element_to_be_clickable((By.XPATH, bed_xpath))))
        driver.execute_script("arguments[0].click();", wait.until(EC.element_to_be_clickable((By.XPATH, bath_xpath))))
        apply_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-testid='apply-button']")))
        driver.execute_script("arguments[0].click();", apply_btn)
        print(f"Selected Bedrooms: {min_beds}, Bathrooms: {min_baths}")
    except Exception as e:
        print("Bed/Bath filter selection failed:", e)

apply_filter("Beds & Baths", handle_bed_bath)

time.sleep(3)

# --- SCRAPING SECTION (unchanged) ---
all_links = []
for page in range(num_pages):
    print(f"Scraping page {page+1}...")
    prev = -1
    while True:
        driver.execute_script("window.scrollBy(0,1500);")
        time.sleep(1.5)
        cards = driver.find_elements(By.XPATH, "//a[@data-testid='property-card-link']")
        if len(cards) == prev:
            break
        prev = len(cards)
    listings = driver.find_elements(By.XPATH, "//ul[@data-testid='d-search-results-listing-cards']//a[@data-testid='d-listing-card-address-link']")
    for a in listings:
        href = a.get_attribute("href")
        if href and href.startswith("http"):
            all_links.append(href)
    print(f"Collected {len(all_links)} links so far.")
    try:
        next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@data-testid='d-button-text' and text()='Next']")))
        driver.execute_script("arguments[0].click();", next_btn)
        time.sleep(3)
    except TimeoutException:
        print("No more pages.")
        break

with open("remax_links.json", "w") as f:
    json.dump(all_links, f, indent=2)
print(f"Saved {len(all_links)} links to remax_links.json")

# --- PROPERTY DETAIL SCRAPER (same as before) ---
def scrape_property(driver):
    try:
        address = driver.find_element(By.XPATH, "//header[@data-testid='d-listing-header']//h1").text.strip()
    except: address = None
    try:
        price = driver.find_element(By.XPATH, "//p[@data-testid='d-listing-header-price']").text.strip()
    except: price = None
    try:
        beds = driver.find_element(By.XPATH, "//p[contains(.,'Beds')]/span").text.strip()
    except: beds = None
    try:
        baths = driver.find_element(By.XPATH, "//p[contains(.,'Baths')]/span").text.strip()
    except: baths = None
    try:
        sqft = driver.find_element(By.XPATH, "//p[contains(.,'Sq Ft')]/span").text.strip()
    except: sqft = None
    try:
        status = driver.find_element(By.XPATH, "//p[contains(.,'Status')]").text.replace("Status ", "").strip()
    except: status = None
    try:
        mls = driver.find_element(By.XPATH, "//p[contains(.,'MLS#')]").text.replace("MLS# ", "").strip()
    except: mls = None

    return {
        "url": driver.current_url,
        "address": address,
        "price": price,
        "beds": beds,
        "baths": baths,
        "sqft": sqft,
        "status": status,
        "mls": mls
    }

tab_count = 7
driver.get("about:blank")
for _ in range(tab_count - 1):
    driver.execute_script("window.open('about:blank','_blank');")
tabs = driver.window_handles
results = []
url_index = 0

while url_index < len(all_links):
    for handle in tabs:
        driver.switch_to.window(handle)
        if url_index >= len(all_links): break
        target_url = all_links[url_index]
        for attempt in range(3):
            try:
                driver.get(target_url)
                time.sleep(3)
                break
            except Exception as e:
                print(f"Retrying {target_url} due to {e}")
                time.sleep(5)
        url_index += 1

    for handle in tabs:
        driver.switch_to.window(handle)
        current_url = driver.current_url
        if current_url == "about:blank":
            continue
        try:
            data = scrape_property(driver)
            results.append(data)
            print(f"[{len(results)}/{len(all_links)}] Scraped {current_url}")
        except TimeoutException:
            print(f"Timeout scraping {current_url}")
        driver.get("about:blank")

with open("remax_data.json", "w") as f:
    json.dump(results, f, indent=2)

print(f"Scraped {len(results)} properties. Data saved to remax_data.json")
driver.quit()
