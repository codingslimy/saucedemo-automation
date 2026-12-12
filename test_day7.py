import pytest
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_checkout_with_fixture(driver):
    # No get_driver() needed! driver comes from conftest.py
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

    checkout.fill_details("Ankit", "Test", "629001")
    WebDriverWait(driver, 10).until(EC.url_contains("checkout-step-two"))
    print(f">>> Total: {checkout.get_total()}")
    time.sleep(1)

    checkout.finish_order()
    success = WebDriverWait(driver, 10).until(
        lambda d: checkout.get_success_message()
    )
    assert success == "Thank you for your order!"
    print(">>> DAY 7 PASSED - Fixture works!")