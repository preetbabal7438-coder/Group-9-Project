
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://ottawatourism.ca/en")
print("Ottawa Tourism website opened successfully")


driver.get("https://ottawatourism.ca/en/event-calendar")
wait = WebDriverWait(driver, 15)
weekend = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[normalize-space()='This weekend']")))
driver.execute_script("arguments[0].click();", weekend)
print("This weekend filter clicked successfully")
print("Page heading:", driver.title)
links = driver.execute_script("return Array.from(document.querySelectorAll('a[href]')).map(a => a.href)")
print("Links found:", len(links))
for href in links:
    if "event" in href.lower():
        print(href)
event_links = [url for url in links if "/en/event-calendar/" in url]
event_links = list(dict.fromkeys(event_links))
print("Event detail links found:", len(event_links))
if event_links:
    driver.get(event_links[0])
    print("Opened event URL:", driver.current_url)

    print("Event page title:", driver.title)
    assert "/en/event-calendar/" in driver.current_url
    assert driver.title.strip()
    print("PASS: Event details page verified")


assert len(event_links) >= 3, "Not enough events found"

for event_url in event_links[:3]:
    driver.get(event_url)
    assert "/en/event-calendar/" in driver.current_url
    assert driver.title.strip()
    print("PASS: Data-driven test:", driver.title)

driver.get("https://ottawatourism.ca/en/event-calendar/invalid-event-12345")
assert "not found" in driver.title.lower() or "404" in driver.title
print("PASS: Negative test - Invalid event handled correctly")

print("Events page URL:", driver.current_url)
input("Press Enter to close browser...")
driver.quit()
