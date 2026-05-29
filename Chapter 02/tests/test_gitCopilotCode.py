from playwright.sync_api import sync_playwright, expect

def test_opencart_imac_purchase():
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # Navigate to login page
        page.goto('https://naveenautomationlabs.com/opencart/index.php?route=account/login')
        
        # Login
        page.fill('#input-email', 'johnpeter123@yopmail.com')
        page.fill('#input-password', 'Test@1234')
        page.click('input[value="Login"]')
        
        # Search for iMac
        page.fill('input[name="search"]', 'iMac')
        page.click('.btn-default[type="button"]')
        
        # Add to cart
        page.click('button[onclick*="cart.add"]')
        
        # Wait for success message and open cart
        page.wait_for_selector('.alert-success')
        page.click('#cart button[type="button"]')
        
        # Verify product in cart
        cart_item = page.locator('.table-striped td:has-text("iMac")')
        expect(cart_item).to_be_visible()
        
        # Close browser
        browser.close()

if __name__ == '__main__':
    test_opencart_imac_purchase()