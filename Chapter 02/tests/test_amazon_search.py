# File: tests/test_amazon_search.py

import pytest
from playwright.sync_api import Page, expect


def test_amazon_playwright_search(page: Page):
    # Step 1: Open Amazon India
    page.goto("https://www.amazon.in")

    # Step 2: Search for "Playwright automation"
    search_box = page.locator("input#twotabsearchtextbox")
    search_box.fill("Playwright automation")
    page.click("input#nav-search-submit-button")

    # Step 3: Click on the first link in search results
    first_result = page.locator("div.s-main-slot div[data-component-type='s-search-result']").first
    first_result.click()

    # Step 4: Verify the product page contains the text
    expect(page.locator("body")).to_contain_text("Web Automation Testing Using Playwright")
    page.wait_for_timeout(2000)
