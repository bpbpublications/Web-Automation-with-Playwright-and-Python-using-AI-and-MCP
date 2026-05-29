from playwright.sync_api import sync_playwright, Page, Route, expect

def test_mock_the_books_api(page: Page):    
    def handle(route: Route):
        json = {
            "id": 1,
            "title": "Web Automation with Playwright",
            "author": "Kailash Pathak",
            "genre": "QA Automation",
            "price": "10.95",
            "rating": "★★★★☆",
            "stock": "22"  
        }
        route.fulfill(json=json)

    # Intercept the route to the books API (broader pattern)
    page.route("**/api/books/*", handle)
    
    # Go to the page
    page.goto("https://danube-webshop.herokuapp.com/books/1")
    expect(page.get_by_text("QA Automation")).to_be_visible()
    expect(page.get_by_text("Left in stock: 22")).to_be_visible()
    expect(page.get_by_text("by Kailash Pathak")).to_be_visible()
    
    page.wait_for_timeout(40000)