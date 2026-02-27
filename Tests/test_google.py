import re 

from playwright.async_api import expect
def test_google_search(page):
    page.wait_for_timeout(3000)
    page.goto('https://www.google.com/')

    try:
        page.get_by_role("button", name='accept all').click(timeout=3000)
    except:
        print("No pop up to accept")
    page.get_by_role("combox", name='search').fill("playwright python")

    page.keyboard.press("Enter")


    expect(page).to_have_title(re.compile("playwright",re.IGNORECASE))