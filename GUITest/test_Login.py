import re
from playwright.sync_api import Page, expect



def test_example(page: Page) -> None:
    page.goto("http://secure.smartbearsoftware.com/samples/TestComplete11/WebOrders/Login.aspx?ReturnUrl=%2fsamples%2fTestComplete11%2fWebOrders%2fDefault.aspx")
    page.get_by_role("textbox", name="Username:").click()
    page.get_by_role("textbox", name="Username:").fill("Tester")
    page.get_by_role("textbox", name="Password:").click()
    page.get_by_role("textbox", name="Password:").fill("test")
    page.get_by_role("button", name="Login").click()
    expect(page.locator("h2")).to_contain_text("List of All Orders")
