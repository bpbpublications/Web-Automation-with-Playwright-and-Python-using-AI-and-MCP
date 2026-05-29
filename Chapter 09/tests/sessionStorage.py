from playwright.sync_api import Page
import pytest

@pytest.fixture(scope="module")
def shared_page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

def test_save_session_storage(shared_page: Page):
    shared_page.goto("https://www.saucedemo.com/v1/index.html")
    shared_page.fill("#user-name", "standard_user"), shared_page.fill("#password", "secret_sauce")
    shared_page.evaluate("() => { sessionStorage.setItem('username', 'standard_user'); sessionStorage.setItem('password', 'secret_sauce'); }")
    shared_page.click("#login-button"), shared_page.wait_for_selector(".inventory_list")
    print("\n✓ Credentials saved to session storage")

def test_reuse_session_storage(shared_page: Page):
    shared_page.goto("https://www.saucedemo.com/v1/index.html")
    username, password = shared_page.evaluate("() => sessionStorage.getItem('username')"), shared_page.evaluate("() => sessionStorage.getItem('password')")
    if username and password:
        shared_page.fill("#user-name", username), shared_page.fill("#password", password)
        shared_page.click("#login-button"), shared_page.wait_for_selector(".inventory_list")
        print(f"\n Auto-login successful using stored credentials\nUsername: {username}")
    else:
        print("\n No credentials found in session storage")