from playwright.sync_api import sync_playwright

def test_multiple_tabs():
    # Initialize Playwright
    with sync_playwright() as p:
        # Launch browser (Chromium in non-headless mode for visibility)
        browser = p.chromium.launch(headless=False, slow_mo=500)  # slow_mo for demo purposes
        context = browser.new_context()

        # Create first tab and navigate to a website
        page1 = context.new_page()
        page1.goto("https://qaautomationlabs.com/")
        print(f"Tab 1 Title: {page1.title()}")

        # Create second tab and navigate to another website
        page2 = context.new_page()
        page2.goto("https://www.python.org")
        print(f"Tab 2 Title: {page2.title()}")

        # Simulate clicking a link that opens a new tab
        # Using a demo site that opens a new tab on click
        page1.goto("https://the-internet.herokuapp.com/windows")
        with context.expect_page() as new_page_info:
            page1.locator("text=Click Here").click()  # Opens a new tab
        page3 = new_page_info.value
        print(f"Tab 3 Title: {page3.title()}")

        # Switch back to the first tab
        page1.bring_to_front()
        print(f"Switched back to Tab 1: {page1.title()}")

        # Interact with the second tab
        page2.bring_to_front()
        page2.fill("#id-search-field", "Playwright Python")
        page2.press("#id-search-field", "Enter")
        print(f"Performed search in Tab 2: {page2.title()}")

        # List all open tabs
        print("\nAll open tabs:")
        for i, page in enumerate(context.pages):
            print(f"Tab {i + 1}: {page.title()}")

        # Close specific tab (e.g., the third tab)
        page3.close()
        print("\nClosed Tab 3")

        # Verify remaining tabs
        print("\nRemaining tabs:")
        for i, page in enumerate(context.pages):
            print(f"Tab {i + 1}: {page.title()}")

        # Close browser
        browser.close()