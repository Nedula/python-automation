from playwright.sync_api import sync_playwright, expect

def test_playwright_core_concepts():
    with sync_playwright() as p:
        # Browser එක open කරන්න
        browser = p.chromium.launch(headless=False, slow_mo=300)
        page = browser.new_page()
        
        print("\n🧪 PLAYLWRIGHT CORE CONCEPTS DEMO 🧪")
        print("=" * 40)
        
        # 1. NAVIGATION - Page එකට යන්න
        page.goto("https://www.saucedemo.com/")
        print("✅ Page loaded")
        
        # 2. WEB-FIRST ASSERTION - Auto-waiting example
        expect(page).to_have_title("Swag Labs")
        print("✅ Title verified (auto-waiting worked)")
        
        # 3. USER-FRIENDLY LOCATORS - getByRole, getByPlaceholder
        page.get_by_placeholder("Username").fill("standard_user")
        page.get_by_placeholder("Password").fill("secret_sauce")
        page.get_by_role("button", name="Login").click()
        print("✅ Logged in using user-friendly locators")
        
        # 4. WAIT FOR STATE - Page load එක wait කරන්න
        page.wait_for_load_state("networkidle")
        print("✅ Waited for page to load completely")
        
        # 5. INTERACTIONS - Click, Fill, Select
        # Product එකක් add to cart කරන්න
        add_btn = page.get_by_role("button", name="Add to cart").first
        add_btn.click()
        print("✅ Clicked Add to Cart")
        
        # Cart badge එක check කරන්න (auto-waiting assertion)
        expect(page.locator(".shopping_cart_badge")).to_have_text("1")
        print("✅ Cart badge updated to 1")
        
        # 6. DROPDOWN - Select option
        page.locator("[data-test='product-sort-container']").select_option("lohi")
        print("✅ Selected dropdown option")
        
        # 7. MULTIPLE ELEMENTS - Count items
        items = page.locator(".inventory_item").all()
        print(f"✅ Found {len(items)} products on page")
        
        # 8. VISIBILITY CHECK - Element visible ද කියලා check
        expect(page.locator(".inventory_item").first).to_be_visible()
        print("✅ First product is visible")
        
        # 9. TEXT CONTENT - Get text from element
        first_item_name = page.locator(".inventory_item_name").first.text_content()
        print(f"✅ First product name: {first_item_name}")
        
        # 10. SCREENSHOT - ඕනෑම තැනක screenshot එකක් ගන්න
        page.screenshot(path="test-results/screenshot.png")
        print("✅ Screenshot saved")
        
        print("=" * 40)
        print("🎉 ALL CORE CONCEPTS DEMONSTRATED! 🎉")
        
        browser.close()

# Run කරන්න
test_playwright_core_concepts()