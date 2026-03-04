from selenium.webdriver.common.by import By


class CartLocators:
    REMOVE_BTN = (
        By.CSS_SELECTOR,
        ".cartItem__actionList a"
    )

    EMPTY_CART_TEXT = (
        By.XPATH,
        "//*[contains(text(),'В корзине пока ничего нет')]"
    )