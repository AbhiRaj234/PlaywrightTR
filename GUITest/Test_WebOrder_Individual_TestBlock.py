import pytest
from playwright.sync_api import Page, expect

expUserName = None   # Global variable for sharing data across tests


def test_create_order(logged_in_page: Page):
    global expUserName
    page = logged_in_page

    page.get_by_role("link", name="Order").nth(1).click()
    assert "/Process.aspx" in page.url

    page.get_by_role("combobox", name="Product:*").select_option("FamilyAlbum")
    page.get_by_label("Quantity:*").fill("5")

    expUserName = f"Megha{int(page.evaluate('Math.random() * 1000'))}"
    page.get_by_label("Customer name:*").fill(expUserName)
    page.get_by_label("Street:*").fill("BTM")
    page.get_by_label("City:*").fill("Bangalore")
    page.get_by_label("Zip:*").fill("560076")
    page.get_by_label("Visa").check()
    page.get_by_label("Card Nr:*").fill("1234567891")
    page.get_by_label("Expire date (mm/yy):*").fill("12/23")
    page.get_by_role("link", name="Process").click()

    new_order = page.locator("//strong[normalize-space()='New order has been successfully added.']")
    expect(new_order).to_contain_text("New order has been successfully added.")

    page.get_by_role("link", name="View all orders").click()
    expect(page.locator(f"//td[normalize-space()='{expUserName}']")).to_have_text(expUserName)

def test_update_order(logged_in_page: Page):
    page = logged_in_page

    page.locator(f"//td[normalize-space()='{expUserName}']//following-sibling::td/input").click()
    page.wait_for_timeout(3000)
    page.locator("#ctl00_MainContent_fmwOrder_TextBox3").clear()
    page.locator("#ctl00_MainContent_fmwOrder_TextBox3").fill("Delhi")
    page.locator("#ctl00_MainContent_fmwOrder_UpdateButton").click()

    expect(
        page.locator(f"//td[normalize-space()='{expUserName}']//following-sibling::td[text()='Delhi']")
    ).to_have_text("Delhi")


def test_delete_order(logged_in_page: Page):
    page = logged_in_page

    page.locator(f"//td[normalize-space()='{expUserName}']//preceding-sibling::td/input").click()
    page.locator("#ctl00_MainContent_btnDelete").click()

    expect(page.locator("#ctl00_MainContent_orderGrid")).not_to_contain_text(expUserName)

