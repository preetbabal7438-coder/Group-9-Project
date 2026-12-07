
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://ottawatourism.ca/en")

wait = WebDriverWait(driver, 20)


from selenium.common.exceptions import TimeoutException

try:
    cookie_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//*[normalize-space()='No, thanks']")
        )
    )
    cookie_button.click()
    print("Cookie banner dismissed successfully")
except TimeoutException:
    print("Cookie button unavailable - continuing")




try:
    search_icon = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "a.search-link"))
    )
    search_icon.click()
    print("Search icon clicked successfully")
except TimeoutException:
    driver.get("https://ottawatourism.ca/en/search")
    print("Opened search page directly")


search_box = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='text']")))
search_box.send_keys("Parliament Hill")
print("Search keyword entered successfully")

search_box.submit()
print("Search submitted successfully")
print("Current page URL:", driver.current_url)
wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h1")))
print("Page heading:", driver.find_element(By.TAG_NAME, "h1").text)
links = driver.find_elements(By.PARTIAL_LINK_TEXT, "Parliament Hill")
print("Parliament Hill links found:", len(links))

for link in links:
    print(link.text, link.get_attribute("href"))


correct_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='parliament-hill-free-tours-and-programming']")))
driver.execute_script("arguments[0].click();", correct_link)
wait.until(EC.url_contains("parliament-hill-free-tours-and-programming"))

print("Parliament Hill result clicked successfully")

print("Opened attraction URL:", driver.current_url)

assert "parliament-hill-free-tours-and-programming" in driver.current_url, "Incorrect attraction page opened"

print("PASS: Parliament Hill attraction page verified")

driver.get("https://ottawatourism.ca/en/search?search=xyznonexistentattraction98765")

assert "No results found." in driver.find_element(By.TAG_NAME, "body").text, "Negative search test failed"


print("PASS: Negative search test verified - No results found")


input("Press Enter to close browser...")
driver.quit()
