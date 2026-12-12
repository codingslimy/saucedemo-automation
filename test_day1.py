from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
driver.maximize_window()

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

time.sleep(5)
print("Login Done! Current URL:", driver.current_url)
print("Page Title:", driver.title)

# driver.quit()  <-- Comment this out for now
#input("Press Enter to close browser...")  # Browser will stay open till you press Enter