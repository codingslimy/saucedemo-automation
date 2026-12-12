from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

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

def test_checkout_with_pom():
    driver = get_driver()
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    login.open()
    time.sleep(1)
    login.login("standard_user", "secret_sauce")
    time.sleep(1)
    WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
    time.sleep(1)

    product = inventory.add_first_product()
    print(f">>> Adding: {product}")
    time.sleep(1)
    inventory.click_add_to_cart()
    time.sleep(1)
    inventory.go_to_cart()
    time.sleep(1)
    WebDriverWait(driver, 10).until(EC.url_contains("cart"))
    time.sleep(1)

    cart.click_checkout()
    time.sleep(1)
    WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-one"))
    time.sleep(1)

    checkout.fill_details("Ankit", "Test", "629001")
    time.sleep(1)
    WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-two"))
    time.sleep(1)
    print(f">>> Total: {checkout.get_total()}")
    time.sleep(1)

    checkout.finish_order()
    time.sleep(1)
    success = WebDriverWait(driver, 10).until(
        lambda d: checkout.get_success_message()
    )
    print(f">>> Success: {success}")
    assert success == "Thank you for your order!"
    print(">>> POM TEST PASSED!")
    time.sleep(3)
    driver.quit()

def test_empty_checkout_with_pom():
    driver = get_driver()
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    login.open()
    time.sleep(1)
    login.login("standard_user", "secret_sauce")
    time.sleep(1)
    WebDriverWait(driver, 10).until(EC.url_contains("inventory"))
    time.sleep(1)
    inventory.click_add_to_cart()
    time.sleep(1)
    inventory.go_to_cart()
    time.sleep(1)
    WebDriverWait(driver, 10).until(EC.url_contains("cart"))
    time.sleep(1)
    cart.click_checkout()
    time.sleep(1)
    checkout.click_continue_empty()
    time.sleep(1)
    error = checkout.get_error()
    print(f">>> Error: {error}")
    assert "First Name is required" in error
    print(">>> POM NEGATIVE TEST PASSED!")
    time.sleep(2)
    driver.quit()