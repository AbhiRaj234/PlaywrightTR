import base64
'''
Imports Python's built-in Base64 library.
Used to decode the password stored inside the JSON file. 
Encoded Password : YWJj
Decoded Password : abc 
Instead of storing plain passwords, they are stored in Base64 format.
'''
import json
import pytest
from playwright.sync_api import Page, expect
from pathlib import Path

# Load test data from JSON file , open() is a built-in Python function.
project_root = Path(__file__).resolve().parents[1]
json_path = project_root / "testData" / "WebOrder_Login.json"

# utf-8 encoding is used to support a wide range of characters, including special characters and non-Latin scripts.
#When the block finishes,Python automatically closes the file.This means Store the opened file object in a variable called f
with open(json_path, encoding="utf-8") as f:
    #json.load() is a built-in Python function that reads the contents of the file and converts it from JSON format into a Python data structure (like a list or dictionary).
    users = json.load(f)

# Esplain @pytest.mark.parametrize("record", users, ids=[u["test_case"] for u in users]) ,
# this line is a decorator provided by the pytest framework. It allows you to run the same test
# function multiple times with different sets of input data. In this case, it takes each record
# from the users list (loaded from the JSON file) and passes it as an argument to the
# test_web_order_login function. The ids parameter is used to provide custom names for each
# test case based on the "test_case" field in the JSON data, making it easier to identify
# which test case corresponds to which set of input data when running the tests.
@pytest.mark.parametrize("record", users, ids=[u["test_case"] for u in users])
#This is simply the parameter name that Pytest will use in your test function.
#It is used only for displaying meaningful test names.Without ids, Pytest would generate generic names like test_web_order_login[0], test_web_order_login[1], etc., which are less informative.

def test_web_order_login(page: Page, record):
    page.goto("http://secure.smartbearsoftware.com/samples/TestComplete11/WebOrders/Login.aspx")

    # Login with username and password from json file
    page.get_by_label("Username:").fill(record["name"])
    page.get_by_label("Password:").fill(base64.b64decode(record["password"]).decode("utf-8"))

    page.get_by_role("button", name="Login").click()

    # Verify successful login
    expect(page).to_have_url("http://secure.smartbearsoftware.com/samples/TestComplete11/WebOrders/default.aspx")
    expect(page.locator("h2")).to_contain_text(record["exp_result"])

    # Logout and check login page again
    page.get_by_role("link", name="Logout").click()
    login = page.locator("#ctl00_MainContent_login_button")
    expect(login).to_be_visible()
