import datetime
import random
import re
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page


def test_AddNote_VerifyNotes(page: Page)-> None:
    page.goto("https://practice.expandtesting.com/notes/app")
    page.get_by_role("link", name="Login").click()
    # page.locator("body").press("NumLock")
    # page.locator("body").press("NumLock")
    page.get_by_test_id("login-email").click()
    page.get_by_test_id("login-email").fill("kanika1@abc.com")
    #page.get_by_test_id("login-email").press("Tab")
    #page.get_by_test_id("login-password").click()
    page.get_by_test_id("login-password").fill("NewNote@123")
    page.get_by_test_id("login-submit").click()
    # page.locator("body").press("NumLock")
    # page.locator("body").press("NumLock")
    page.get_by_test_id("add-new-note").click()
    page.get_by_test_id("note-category").select_option("Work")
    #page.get_by_test_id("note-title").click()

    # microsec = datetime.now().time().microsecond
    # ExpUserName = f"Megha{microsec}"

    note_Title = f"Playwright_Note1{random.randint(1, 100000)}"
    page.get_by_test_id("note-title").fill(note_Title)
    #page.get_by_test_id("note-submit").click()
    #page.get_by_test_id("note-description").click()
    page.get_by_test_id("note-description").fill("It's a new Playwright Code with New Note 1.")
    page.get_by_test_id("note-submit").click()
    page.wait_for_timeout(5000)
    # expect(page.get_by_test_id("note-card-title")).to_contain_text(note_Title)
    #expect(page.get_by_test_id("note-card-title")).to_have_text(note_Title)
    expect(page.get_by_text(note_Title)).to_have_text(note_Title)
    page.get_by_test_id("logout").click()