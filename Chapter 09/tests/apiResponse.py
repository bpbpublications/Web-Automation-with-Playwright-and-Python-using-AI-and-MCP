from playwright.sync_api import sync_playwright, Page, Route, expect
import json
def test_mock_the_books_api(page: Page):    
    def handle(route: Route):
        new_book = {
            "id": 199,
            "title": "Web Automation with Playwright and Type Script",
            "author": "Kailash Pathak",
            "genre": "QA Automation Engineer",
            "price": "13.95",
            "rating": "★★★☆",
            "stock": "34"  
        }
        route.fulfill(
            status=200,
            content_type="application/json",
            body=json.dumps(new_book)
        )
    page.route("**/api/books/199", handle)
    page.goto("https://danube-webshop.herokuapp.com/books/199")
    expect(page.get_by_text("QA Automation")).to_be_visible()
    expect(page.get_by_text("by Kailash Pathak")).to_be_visible()