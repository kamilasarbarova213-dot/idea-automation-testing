from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.main_locators import MainLocators


class MainPage:

    def __init__(self, driver):
        self.driver = driver

    def go_home(self):
        self.driver.get("https://idea.uz/")

    def change_language_to_uz(self):

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                MainLocators.LANGUAGE_BUTTON
            )
        ).click()

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                MainLocators.UZBEK_LANGUAGE
            )
        ).click()

    def is_language_changed(self):

        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                MainLocators.UZ_TEXT_CHECK
            )
        )

    def open_catalog(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(MainLocators.CATALOG_BUTTON)
        ).click()

    def open_first_category(self):
        category = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(MainLocators.FIRST_CATEGORY)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            category
        )

        category.click()