from playwright.sync_api import sync_playwright, expect

def test_full():
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False)
        context=browser.new_context()
        page=context.new_page()

        page.goto("https://the-internet.herokuapp.com/login")

        page.locator("#username").fill("tomsmith")
        page.locator("#Password").fill("SuperSecretPassword!")
        page.locator("button[type='submit']").click()

        expect(page.locator(".flash.success")).to_be_visible()

        print("login successful")

        page.goto("https://the-internet.herokuapp.com/javascript_alerts")

        page.on ("dialog",lambda dialog: dialog.accept())
        page.click("text=click for JS Alert")

        print("Alert handeled")

        request_context=p.request.new_context()
        response=request_context.get("https://reqres.in/api/users/2")

        assert response.status==200
        print("API Status:",response.status)

        browser.close()