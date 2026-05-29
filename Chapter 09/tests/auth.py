import os
from playwright.sync_api import sync_playwright

os.makedirs("playwright/.auth", exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch()
    context = browser.new_context()
    page = context.new_page()
    
    page.goto("https://www.saucedemo.com")
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()
    page.wait_for_url("**/inventory.html")
    
    context.storage_state(path="playwright/.auth/state.json")
    browser.close()
    print("Auth saved!")