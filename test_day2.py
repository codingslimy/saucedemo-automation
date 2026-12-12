from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.saucedemo.com/")

driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys("standard_user")
driver.find_element(By.XPATH, "//input[@id='password']").send_keys("secret_sauce")
driver.find_element(By.XPATH, "//input[@id='login-button']").click()
time.sleep(2)

price = driver.find_element(By.CSS_SELECTOR, ".inventory_item_price").text
print("TASK 2 - Price:", price)

# Add 1st product
driver.find_element(By.XPATH, "//button[text()='Add to cart']").click()
time.sleep(1)

# Add 2nd product
driver.find_element(By.XPATH, "(//button[text()='Add to cart'])[1]").click()
time.sleep(1)

# TASK 3 - FIXED with Wait
badge_element = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
)
print("TASK 3 - Cart badge shows:", badge_element.text)

driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()
time.sleep(2)

driver.find_element(By.XPATH, "//button[text()='Open Menu']").click()
time.sleep(1)
driver.find_element(By.XPATH, "//a[text()='Logout']").click()
time.sleep(1)

#input("Press Enter to close...")