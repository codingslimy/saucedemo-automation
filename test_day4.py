from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

def get_driver():
    options = Options()
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-save-password-bubble")
    options.add_argument("--disable-features=PasswordLeakDetection")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver

def test_full_checkout():
    driver = get_driver()
    driver.get("https://www.saucedemo.com/")

    # 1. LOGIN
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
    print(">>> 1. Logged in")
    time.sleep(1)

    # 2. ADD PRODUCT TO CART
    product_name = driver.find_element(By.CSS_SELECTOR, ".inventory_item_name").text
    print(f">>> 2. Adding: {product_name}")
    driver.find_element(By.XPATH, "//button[text()='Add to cart']").click()
    time.sleep(1)

    # 3. GO TO CART
    driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()
    WebDriverWait(driver, 10).until(EC.url_contains("cart"))
    print(">>> 3. In Cart page")
    time.sleep(1)

    # 4. CLICK CHECKOUT
    driver.find_element(By.XPATH, "//button[text()='Checkout']").click()
    WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-one"))
    print(">>> 4. On Checkout Info page")
    time.sleep(1)

    # 5. FILL CHECKOUT DETAILS
    driver.find_element(By.ID, "first-name").send_keys("Ankita")
    driver.find_element(By.ID, "last-name").send_keys("Test")
    driver.find_element(By.ID, "postal-code").send_keys("629001")
    time.sleep(1)
    driver.find_element(By.ID, "continue").click()
    WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-two"))
    print(">>> 5. Details filled, on Overview page")
    time.sleep(1)

    # 6. VERIFY PRICE + FINISH
    total = driver.find_element(By.CSS_SELECTOR, ".summary_total_label").text
    print(f">>> 6. Total: {total}")
    driver.find_element(By.ID, "finish").click()
    time.sleep(1)

    # 7. VERIFY ORDER SUCCESS
    success_msg = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".complete-header"))
    ).text
    print(f">>> 7. Success Message: {success_msg}")

    assert success_msg == "Thank you for your order!"
    print(">>> CHECKOUT PASSED - Full E2E Order Completed!")
    time.sleep(2)
    driver.quit()

def test_checkout_with_empty_details():
    driver = get_driver()
    driver.get("https://www.saucedemo.com/")

    # 1. LOGIN
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
    print(">>> 1. Logged in")
    time.sleep(1)

    # 2. ADD PRODUCT
    driver.find_element(By.XPATH, "//button[text()='Add to cart']").click()
    time.sleep(1)

    # 3. GO TO CART
    driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()
    WebDriverWait(driver, 10).until(EC.url_contains("cart"))
    print(">>> 3. In Cart page")
    time.sleep(1)

    # 4. CLICK CHECKOUT
    driver.find_element(By.XPATH, "//button[text()='Checkout']").click()
    WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-one"))
    print(">>> 4. On Checkout Info page")
    time.sleep(1)

    # 5. CLICK CONTINUE WITHOUT FILLING ANYTHING
    driver.find_element(By.ID, "continue").click()
    time.sleep(1)

    # 6. VERIFY ERROR MESSAGE
    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    ).text
    print(f">>> 6. Error shown: {error}")

    assert "First Name is required" in error
    print(">>> EMPTY CHECKOUT PASSED - Error correctly shown!")
    time.sleep(2)
    driver.quit()