from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.chrome.options import Options

def get_driver():
    options = Options()
    # Disable Chrome password manager + breach popup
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

def test_valid_login():
    driver = get_driver()
    driver.get("https://www.saucedemo.com/")
    time.sleep(1)
    driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys("standard_user")
    driver.find_element(By.XPATH, "//input[@id='password']").send_keys("secret_sauce")
    time.sleep(1)
    driver.find_element(By.XPATH, "//input[@id='login-button']").click()
    WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
    assert "inventory" in driver.current_url
    print(">>> Valid Login PASSED - We are on Inventory Page")
    time.sleep(2)
    driver.quit()

def test_invalid_login():
    driver = get_driver()
    driver.get("https://www.saucedemo.com/")
    time.sleep(1)
    driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys("wrong_user")
    driver.find_element(By.XPATH, "//input[@id='password']").send_keys("wrong_pass")
    time.sleep(1)
    driver.find_element(By.XPATH, "//input[@id='login-button']").click()
    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    ).text
    assert "Username and password do not match" in error
    print(f">>> Invalid Login PASSED - Error shown: {error}")
    time.sleep(2)
    driver.quit()

def test_add_to_cart():
    driver = get_driver()
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # FIX 1: Wait till inventory page loads BEFORE doing anything
    WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
    time.sleep(1)

    # FIX 2: Wait till Add to cart button is CLICKABLE, then click
    add_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='Add to cart']"))
    )
    add_btn.click()
    time.sleep(1)

    badge = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    ).text

    assert badge == "1"
    print(">>> Add to Cart PASSED - Badge is 1, product added")
    time.sleep(2)
    driver.quit()
    
def test_verify_product_in_cart():
    driver = get_driver()
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
    time.sleep(1)

    # 1. Remember which product we are adding
    product_name = driver.find_element(By.CSS_SELECTOR, ".inventory_item_name").text
    print(f">>> Adding product: {product_name}")
    time.sleep(1)

    # 2. Add to cart
    add_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='Add to cart']"))
    )
    add_btn.click()
    time.sleep(1)

    # 3. Verify badge is 1
    badge = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    ).text
    assert badge == "1"
    print(">>> Badge is 1 - Product added")

    # 4. Go to Cart page
    driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()
    WebDriverWait(driver, 10).until(EC.url_contains("cart"))
    time.sleep(1)

    # 5. Verify SAME product is visible in cart
    cart_product = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".inventory_item_name"))
    ).text

    print(f">>> Product in cart: {cart_product}")
    assert cart_product == product_name
    print(f">>> VERIFIED - '{cart_product}' is in cart correctly!")

    time.sleep(2)
    driver.quit()

def test_logout():
    driver = get_driver()
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
    time.sleep(1)
    driver.find_element(By.XPATH, "//button[text()='Open Menu']").click()
    time.sleep(1)
    driver.find_element(By.XPATH, "//a[text()='Logout']").click()
    WebDriverWait(driver, 10).until(EC.url_to_be("https://www.saucedemo.com/"))
    assert driver.current_url == "https://www.saucedemo.com/"
    print(">>> Logout PASSED - Back on login page")
    time.sleep(2)
    driver.quit()