from pages.login_page import LoginPage


def test_login(driver):

    driver.get("https://idea.uz/")

    login = LoginPage(driver)

    login.open_login_modal()
    login.enter_phone("998990338063")
    login.enter_password("Kammy_2112")
    login.click_submit()
    assert login.is_logged_in(), "Login failed"