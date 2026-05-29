from playwright.sync_api import sync_playwright, expect

BASE_URL = "https://api.restful-api.dev"

def test_get_all_objects():
    """Test GET request to retrieve all objects."""
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        request = context.request
        response = request.get(f"{BASE_URL}/objects")
        # Assertions
        assert response.status == 200
        response_body = response.json()
        print("the response body",response_body)
        assert isinstance(response_body, list)
        assert len(response_body) > 0  # At least one object exists
        browser.close()