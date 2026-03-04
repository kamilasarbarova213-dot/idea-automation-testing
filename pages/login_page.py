from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
import time


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

        self.open_login = (By.XPATH, "//span[normalize-space()='Войти']")
        self.phone = (By.NAME, "phone_number")
        self.password = (By.NAME, "password")
        self.submit = (By.CSS_SELECTOR, "body > div.fade.modal.show > div > div > div.modal-body > form > button")
        self.profile = (By.CSS_SELECTOR, "a[href='/cabinet/profile']")

    def open_login_modal(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.open_login)
        ).click()

    def enter_phone(self, phone):
        phone_input = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.phone)
        )

        phone_input.click()
        phone_input.send_keys(Keys.CONTROL + "a")
        phone_input.send_keys(Keys.BACKSPACE)

        for digit in phone:
            phone_input.send_keys(digit)
            time.sleep(0.1)

    def enter_password(self, password):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.password)
        ).send_keys(password)

    def click_submit(self):
        button = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.submit)
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", button)

        WebDriverWait(self.driver, 15).until(lambda d: button.is_enabled())

        self.driver.execute_script("arguments[0].click();", button)

    def is_logged_in(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.profile)
        )

    def is_logged_in(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.profile)
        )

    def wait_until_modal_closed(self):
        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(
                (By.CSS_SELECTOR, ".modal.show")
            )
        )