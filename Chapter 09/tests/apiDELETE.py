import json
from playwright.sync_api import sync_playwright

BASE_URL = "https://api.restful-api.dev"

def test_delete_object():
    create_payload = {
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

        # First, create the object with POST
        post_response = request.post(
            f"{BASE_URL}/objects",
            data=json.dumps(create_payload),
            headers={"Content-Type": "application/json"}
        )
        assert post_response.status == 200
        post_body = post_response.json()
        object_id = post_body["id"]
        print("the created object id= = => ",object_id)

        # Now, delete the object with DELETE
        delete_response = request.delete(f"{BASE_URL}/objects/{object_id}")
        print("the delete response body",delete_response.json())
        assert delete_response.status == 200
        delete_body = delete_response.json()
        assert "message" in delete_body

        browser.close()