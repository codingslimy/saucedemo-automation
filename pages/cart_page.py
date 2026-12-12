from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_btn = (By.XPATH, "//button[text()='Checkout']")

    def click_checkout(self):
        self.driver.find_element(*self.checkout_btn).click()