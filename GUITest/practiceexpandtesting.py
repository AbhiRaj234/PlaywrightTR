import datetime
import random
from playwright.sync_api import Page, expect


def create_note(page: Page) -> str:
    page.get_by_test_id("add-new-note").click()
    page.get_by_test_id("note-category").select_option("Work")
    note_title = f"Playwright_Note1{random.randint(1, 100000)}"
    page.get_by_test_id("note-title").fill(note_title)
    page.get_by_test_id("note-description").fill(
        f"Hey Adding my note using Playwright on {datetime.datetime.now()}"
    )
    page.get_by_test_id("note-submit").click()
    return note_title

def test_verify_note(logged_in_page_for_practice: Page):
    note_title = create_note(logged_in_page_for_practice)
    logged_in_page_for_practice.reload()
    expect(logged_in_page_for_practice.get_by_text(note_title)).to_be_visible()

def test_edit_note(logged_in_page_for_practice: Page):
    note_title = create_note(logged_in_page_for_practice)
    note_card = logged_in_page_for_practice.get_by_test_id("note-card").filter(
        has_text=note_title
    )
    note_card.get_by_test_id("note-edit").click()
    updated_title = f"Updated {note_title}"
    logged_in_page_for_practice.get_by_test_id("note-title").fill(updated_title)
    logged_in_page_for_practice.get_by_test_id("note-description").fill("This note has been updated.")
    logged_in_page_for_practice.get_by_role("button", name="Save").click()
    expect(logged_in_page_for_practice.get_by_text(updated_title)).to_be_visible()


