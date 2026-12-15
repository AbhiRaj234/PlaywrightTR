# from playwright.sync_api import expect, Playwright, sync_playwright
# import pytest
# @pytest.fixture(scope="module")
# def logged_in_page(browser):
#     page = browser.new_page()
#     page.goto("http://secure.smartbearsoftware.com/samples/TestComplete11/WebOrders/Login.aspx")
#     page.get_by_label("Username:").fill("Tester")
#     page.get_by_label("Password:").fill("test")
#     page.get_by_role("button", name="Login").click()
#     expect(page).to_have_url("http://secure.smartbearsoftware.com/samples/TestComplete11/WebOrders/default.aspx")
#
#     # yield keeps the browser open for the tests in this module
#     yield page
#
#     # Teardown (runs after all tests in the module)
#     page.get_by_role("link", name="Logout").click()
#     expect(page).to_have_url(
#         "http://secure.smartbearsoftware.com/samples/TestComplete11/WebOrders/Login.aspx?ReturnUrl=%2fsamples%2fTestComplete11%2fWebOrders%2fDefault.aspx"
#     )
#     page.close()