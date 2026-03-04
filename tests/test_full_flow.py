from pages.login_page import LoginPage
from pages.search_page import SearchPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
import time
from pages.main_page import MainPage
from selenium.webdriver.support.ui import WebDriverWait

def test_full_flow(driver):

    driver.get("https://idea.uz/")

    # --- LOGIN ---
    login = LoginPage(driver)
    login.open_login_modal()
    login.enter_phone("998990338063")
    login.enter_password("Kammy_2112")
    login.click_submit()

    assert login.is_logged_in()

    login.wait_until_modal_closed()

    driver.execute_script("""
        let modal = document.querySelector('.modal.show');
        if (modal) { modal.remove(); }
    """)

    WebDriverWait(driver, 10).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )

    # --- SEARCH ---
    search = SearchPage(driver)
    search.enter_query("iphone")
    search.submit_search()

    results = search.get_search_results()
    assert len(results) > 0

    # --- OPEN PRODUCT ---
    search.open_first_product()

    # --- ADD TO CART ---
    product = ProductPage(driver)
    product.add_to_cart()

    # --- GO TO CART ---
    product.go_to_cart()

    # --- REMOVE PRODUCT ---
    cart = CartPage(driver)
    cart.remove_product()
    time.sleep(3)
    assert cart.is_cart_empty()

    # --- CHANGE LANGUAGE ---
    main = MainPage(driver)
    main = MainPage(driver)
    main.go_home()

    WebDriverWait(driver, 15).until(
        lambda d: not d.find_elements(
            "css selector",
            "div.position-fixed.bg-white"
        )
    )

    main.change_language_to_uz()
    assert main.is_language_changed()

    time.sleep(3)

    main.open_catalog()
    main.open_first_category()

    time.sleep(2)

    # скролл вниз
    driver.execute_script("window.scrollBy(0, 600);")
    time.sleep(2)