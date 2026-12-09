import re
from os import name

from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page


def test_bleza_demo(page: Page) -> None:
    page.goto("https://blazedemo.com")
    # select from dropdown
    page.locator("//select[@name='fromPort']").select_option("Boston")
    page.locator("//select[@name='toPort']").select_option("London")
