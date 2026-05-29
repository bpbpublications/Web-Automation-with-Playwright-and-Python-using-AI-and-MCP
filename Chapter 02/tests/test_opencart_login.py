import pytest
import re
from playwright.sync_api import Page, expect

def test_opencart_login(page: Page):
    # Open the login page
    page.goto("https://naveenautomationlabs.com/opencart/index.php?route=account/login")

    # Enter login credentials
    page.fill("input#input-email", "johnpeter123@yopmail.com")
    page.fill("input#input-password", "Test@1234")
    # Click on login button
    page.click("input[value='Login']")
    # Visibility check using Assertions
    expect(page.locator("h2:has-text('My Account')")).to_be_visible()
    expect(page.locator("h2:has-text('My Orders')")).to_be_visible()
    expect(page.locator("h2:has-text('My Affiliate Account')")).to_be_visible()
    expect(page.locator("h2:has-text('Newsletter')")).to_be_visible()
    # Add Items into the cart
    page.click("img[title='naveenopencart']")
    macbook_card = page.locator("div.product-thumb").filter(has_text="MacBook")
    macbook_card.locator("button[onclick*='cart.add']").click()
    expect(page.locator("div.alert-success")).to_contain_text("Success: You have added MacBook to your shopping cart!")
    # Verify addded Items into the cart and proceed to checkout
    page.click("span#cart-total")
    cart_dropdown = page.locator("ul.dropdown-menu.pull-right")
    expect(cart_dropdown.get_by_text("MacBook")).to_be_visible()
    expect(cart_dropdown.get_by_text("Checkout")).to_be_visible()
    page.wait_for_timeout(2000)
    cart_dropdown.get_by_text("Checkout").click()
    expect(page).to_have_url(re.compile(r".*/checkout.*"))
    expect(page.locator("h1:has-text('Checkout')")).to_be_visible()
    # Remove the item from the cart and verify message "Your shopping cart is empty!"
    page.wait_for_timeout(2000)
    page.click("span#cart-total")
    page.wait_for_selector("ul.dropdown-menu.pull-right", state="visible")
    page.click("button[title='Remove']")
    expect(page.locator("ul.dropdown-menu.pull-right")).to_contain_text("Your shopping cart is empty!")
   # Click "My Account" and Logout from the application
    page.locator("a[title='My Account']").click()
    logout_link = page.get_by_role("link", name="Logout")
    logout_link.wait_for(state="visible", timeout=5000)
    logout_link.click()
    page.wait_for_timeout(8000)