import json
import pytest
from playwright.sync_api import Page, expect
from conftest import get_project_root

# Read JSON data
json_path = get_project_root() / "testData" / "WebOrder_Login.json"
with open(json_path) as f:
    users = json.load(f)


@pytest.mark.parametrize("record", users, ids=[u["test_case"] for u in users])
def test_web_order_login(page: Page, record):
    # Go to login page
    page.goto("http://secure.smartbearsoftware.com/samples/TestComplete11/WebOrders/Login.aspx")

    # Fill credentials
    page.get_by_label("Username:").fill(record["uname"])
    page.get_by_label("Password:").fill(record["password"])
    page.get_by_role("button", name="Login").click()

    # Check expected result
    if record["exp_res"] == "Logout":
        # Successful login → verify logout link
        expect(page.locator("a#ctl00_logout")).to_have_text(record["exp_res"])
        page.locator("a#ctl00_logout").click()
        page.wait_for_load_state()

    else:
        # Failed login → verify error message
        expect(page.locator("span#ctl00_MainContent_status")).to_have_text(record["exp_res"])
