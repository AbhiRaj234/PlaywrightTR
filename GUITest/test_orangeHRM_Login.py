import re
from os import name

from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

def test_orangehrm_login(page: Page) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_placeholder("Username").click()
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").click()
    page.get_by_placeholder("Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role(("heading"),name ='Dashboard')).to_be_visible()