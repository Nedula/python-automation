import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.locator("canvas").click(position={"x":113,"y":83})
    page.locator("canvas").click(position={"x":270,"y":75})
    page.locator("span").filter(has_text="Travel Allowance Accommodation").click()
    page.get_by_role("menuitem", name="Logout").click()
    page.get_by_role("textbox", name="Password").click()
    expect(page.locator("form")).to_contain_text("Password")
    page.locator("div").filter(has_text=re.compile(r"^Username$")).nth(1).click()
    page.get_by_text("Username", exact=True).click()
    page.get_by_text("Username", exact=True).click()
    page.get_by_role("textbox", name="Username").click()