from pages.search_page import SearchPage


def test_search(driver):

    driver.get("https://idea.uz/")

    search = SearchPage(driver)

    search.enter_query("iphone")
    search.submit_search()

    results = search.get_search_results()
    assert len(results) > 0

    search.open_first_product()