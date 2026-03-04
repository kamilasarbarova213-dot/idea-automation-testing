from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.product_locators import ProductLocators


class ProductPage:

    def __init__(self, driver):
        self.driver = driver

    def add_to_cart(self):

        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(ProductLocators.ADD_TO_CART_BTN)
        )

        self.driver.execute_script(
            "arguments[0].click();",
            button
        )

    def go_to_cart(self):
        cart_icon = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(ProductLocators.CART_ICON)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            cart_icon
        )

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(ProductLocators.CART_ICON)
        )

        self.driver.execute_script(
            "arguments[0].click();",
            cart_icon
        )

        WebDriverWait(self.driver, 10).until(
            EC.url_contains("/cabinet/cart")
        )