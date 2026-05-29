import json
from playwright.sync_api import sync_playwright
BASE_URL = "https://api.restful-api.dev"
def test_post_create_object():
    payload = {
        "name": "Apple MacBook Pro 16",
        "data": {
            "year": 2019,
            "price": 1849.99,
            "CPU model": "Intel Core i9",
            "Hard disk size": "1 TB"
        }
    }
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        request = context.request

        # Send POST request
        response = request.post(
            f"{BASE_URL}/objects",
            data=json.dumps(payload),
            headers={"Content-Type": "application/json"}
        )

        # Assertions
        assert response.status == 200
        response_body = response.json()
        assert "id" in response_body
        assert response_body["name"] == "Apple MacBook Pro 16"
        assert response_body["data"]["year"] == 2019
        assert response_body["data"]["price"] == 1849.99
        assert response_body["data"]["CPU model"] == "Intel Core i9"
        assert response_body["data"]["Hard disk size"] == "1 TB"
        created_id = response_body["id"]
        print(f"Created object ID: {created_id}") 

        browser.close()