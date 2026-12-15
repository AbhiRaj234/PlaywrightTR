import datetime
import random
import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="module")
def created_note(logged_in_page_for_practice: Page) -> str:
    logged_in_page_for_practice.get_by_test_id("add-new-note").click()
    logged_in_page_for_practice.get_by_test_id("note-category").select_option("Work")
    note_title = f"Playwright_Note1{random.randint(1, 100000)}"
    logged_in_page_for_practice.get_by_test_id("note-title").fill(note_title)
    logged_in_page_for_practice.get_by_test_id("note-description").fill(
        f"Hey Adding my note using Playwright on {datetime.datetime.now()}"
    )
    logged_in_page_for_practice.get_by_test_id("note-submit").click()
    return note_title


def test_edit_note(logged_in_page_for_practice: Page, created_note: str):
    note_card = logged_in_page_for_practice.get_by_test_id("note-card").filter(
        has_text=created_note
    )
    note_card.get_by_test_id("note-edit").click()
    logged_in_page_for_practice.get_by_test_id("note-title").fill(f"Updated {created_note}")
    logged_in_page_for_practice.get_by_test_id("note-description").fill("This note has been updated.")
    logged_in_page_for_practice.get_by_role("button", name="Save").click()


def test_verify_note(logged_in_page_for_practice: Page, created_note: str):
    logged_in_page_for_practice.reload()
    updated_note = f"Updated {created_note}"
    expect(logged_in_page_for_practice.get_by_text(updated_note)).to_have_text(updated_note)