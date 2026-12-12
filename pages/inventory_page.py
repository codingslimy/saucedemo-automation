from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.first_add_btn = (By.XPATH, "//button[text()='Add to cart']")
        self.cart_link = (By.CSS_SELECTOR, ".shopping_cart_link")
        self.first_product_name = (By.CSS_SELECTOR, ".inventory_item_name")

    def add_first_product(self):
        return self.driver.find_element(*self.first_product_name).text

    def click_add_to_cart(self):
        self.driver.find_element(*self.first_add_btn).click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_link).click()