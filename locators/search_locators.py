from selenium.webdriver.common.by import By


class SearchLocators:
    SEARCH_INPUT = (By.CSS_SELECTOR, "#__next > div.wrapper > div > div.header > header > div.headerDesktopBottom > div > div > form > input")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "#__next > div.wrapper > div > div.header > header > div.headerDesktopBottom > div > div > form > button")
    PRODUCT_CARD = (By.CSS_SELECTOR, "#__next > div.wrapper > div > div.content-wrapper > div.search > div > div > div.col-lg-9 > div.productsWrap.row.gx-8.gx-lg-12.grid > div:nth-child(1) > div > div.productCard__content")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "#__next > div.wrapper > div > div.content-wrapper > div.search > div > div > div.col-lg-9 > div.productsWrap.row.gx-8.gx-lg-12.grid > div:nth-child(1) > div > div.productCard__content > div.productCard__footer > a.appIconBtn.d-none.d-lg-flex")