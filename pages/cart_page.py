from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.cart_locators import CartLocators


class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def remove_product(self):
        remove_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(CartLocators.REMOVE_BTN)
        )

        self.driver.execute_script(
            "arguments[0].click();",
            remove_btn
        )

        # Ждём появления блока "Корзина пуста"
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                CartLocators.EMPTY_CART_TEXT
            )
        )

    def is_cart_empty(self):
        return len(self.driver.find_elements(
            *CartLocators.EMPTY_CART_TEXT
        )) > 0