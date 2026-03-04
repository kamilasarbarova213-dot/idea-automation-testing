from selenium.webdriver.common.by import By


class MainLocators:

    LANGUAGE_BUTTON = (By.CSS_SELECTOR, "#__next > div.wrapper > div > div.header > header > div.headerDesktopTop > div > div > div > div > a")

    UZBEK_LANGUAGE = (
        By.CSS_SELECTOR,
        "#__next > div.wrapper > div > div.header > header > div.headerDesktopTop > div > div > div > div > div > ul > li:nth-child(2) > a"
    )

    UZ_TEXT_CHECK = (
        By.CSS_SELECTOR,
        "#__next > div.wrapper > div > div.header > header > div.headerDesktopTop > div > div > nav > ul > li.d-flex.align-middle > a"
    )

    CATALOG_BUTTON = (By.CSS_SELECTOR, "#header-desktop-btn")
    FIRST_CATEGORY = (By.CSS_SELECTOR, "#__next > div.wrapper > div > div.header > header > div.container > div > div > div.col-lg-4.col-xl-22 > ul > li.active > a")