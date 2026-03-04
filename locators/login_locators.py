from selenium.webdriver.common.by import By


class LoginLocators:

    LOGIN_OPEN_BTN = (By.XPATH, "//span[normalize-space()='Войти']")

    PHONE_INPUT = (By.NAME, "phone_number")
    PASSWORD_INPUT = (By.NAME, "password")

    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    PROFILE = (By.CSS_SELECTOR, "a[href='/cabinet/profile']")