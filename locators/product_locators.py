from selenium.webdriver.common.by import By


class ProductLocators:

    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "#__next > div.wrapper > div > div.content-wrapper > section.view > div > div:nth-child(3) > div:nth-child(1) > div.col-lg-3.mb-3 > div > div > a.appBtn.whiteBtn.w-100.mt-2")
    CART_ICON = (
        By.CSS_SELECTOR,
        "a[href='/cabinet/cart']"
    )