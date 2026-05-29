import pytest
from playwright.sync_api import Page, BrowserContext

def test_with_authenticated_state(page: Page):
    # Navigate directly to inventory page (already authenticated)
    page.goto('https://www.saucedemo.com/inventory.html')
    
    # Verify authentication - check if products are visible
    page.wait_for_selector(".inventory_item", timeout=10000)
    assert page.locator(".inventory_item").count() > 0
    
    # Continue with your test logic
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    
    # Verify item was added to cart
    assert page.locator(".shopping_cart_badge").inner_text() == "1"
