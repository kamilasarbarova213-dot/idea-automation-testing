from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.search_locators import SearchLocators
import time


class SearchPage:

    def __init__(self, driver):
        self.driver = driver

    def enter_query(self, text):

        search_input = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(SearchLocators.SEARCH_INPUT)
        )

        search_input.click()
        search_input.clear()
        search_input.send_keys(text)

    def submit_search(self):

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(SearchLocators.SEARCH_BUTTON)
        ).click()

    def get_search_results(self):

        wait = WebDriverWait(self.driver, 20)

        wait.until(lambda d: "search" in d.current_url)

        wait.until(
            EC.presence_of_element_located(SearchLocators.PRODUCT_CARD)
        )

        return self.driver.find_elements(*SearchLocators.PRODUCT_CARD)

    def open_first_product(self):
        results = self.get_search_results()

        # находим ссылку внутри первой карточки
        link = results[0].find_element(By.CSS_SELECTOR, "a[href]")

        # берём реальный URL товара
        href = link.get_attribute("href")

        # переходим напрямую
        self.driver.get(href)

    def add_first_product_to_cart(self):
        results = self.get_search_results()

        first_card = results[0]

        add_button = first_card.find_element(*SearchLocators.ADD_TO_CART_BTN)

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            add_button
        )

        self.driver.execute_script(
            "arguments[0].click();",
            add_button
        )