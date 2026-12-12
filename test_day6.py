import pytest
import time
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def get_driver():
    options = Options()
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-save-password-bubble")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver

# --- DATA SETS ---
# Same test will run 3 times, once for each person
checkout_data = [
    ("Ankita", "Test", "629001"),
    ("Priya", "Sharma", "600001"),
    ("Rahul", "Verma", "110001"),
]

@pytest.mark.parametrize("first, last, zip_code", checkout_data)
def test_checkout_with_different_users(first, last, zip_code):
    driver = get_driver()
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    login.open()
    time.sleep(1)
    login.login("standard_user", "secret_sauce")
    WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
    time.sleep(1)

    inventory.click_add_to_cart()
    time.sleep(1)
    inventory.go_to_cart()
    WebDriverWait(driver, 10).until(EC.url_contains("cart"))
    time.sleep(1)

    cart.click_checkout()
    WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-one"))
    time.sleep(1)

    print(f">>> Testing Checkout for: {first} {last} - {zip_code}")
    checkout.fill_details(first, last, zip_code)
    WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-two"))
    time.sleep(1)

    print(f">>> Total: {checkout.get_total()}")
    checkout.finish_order()
    success = WebDriverWait(driver, 10).until(
        lambda d: checkout.get_success_message()
    )
    assert success == "Thank you for your order!"
    print(f">>> PASSED for {first} {last}")
    time.sleep(2)
    driver.quit()

# --- LOGIN DATA DRIVEN ---
login_data = [
    ("standard_user", "secret_sauce", True),   # Should pass
    ("locked_out_user", "secret_sauce", False), # Should fail - locked
    ("problem_user", "secret_sauce", True),    # Should pass
    ("wrong_user", "wrong_pass", False),       # Should fail
]

@pytest.mark.parametrize("username, password, should_pass", login_data)
def test_login_with_different_users(username, password, should_pass):
    driver = get_driver()
    login = LoginPage(driver)
    login.open()
    time.sleep(1)
    login.login(username, password)
    time.sleep(1)

    if should_pass:
        WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
        print(f">>> LOGIN PASSED for {username}")
        assert "inventory" in driver.current_url
    else:
        error = login.get_error()
        print(f">>> LOGIN FAILED as expected for {username}: {error}")
        assert error != ""
    time.sleep(1)
    driver.quit()