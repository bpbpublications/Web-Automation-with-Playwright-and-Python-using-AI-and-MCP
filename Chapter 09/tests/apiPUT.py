import json
from playwright.sync_api import sync_playwright
BASE_URL = "https://api.restful-api.dev"

def test_put_update_object():
    create_payload = {
        "name": "Apple MacBook Pro 16",
        "data": {
            "year": 2019,
            "price": 1849.99,
            "CPU model": "Intel Core i9",
            "Hard disk size": "1 TB"
        }
    }
    update_payload = {
        "name": "Apple MacBook Pro 16 Updated",
        "data": {
            "year": 2020,
            "price": 2049.99,
            "CPU model": "Intel Core i9",
            "Hard disk size": "2 TB",
            "color": "silver"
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

        # Now, update the object with PUT
        put_response = request.put(
            f"{BASE_URL}/objects/{object_id}",
            data=json.dumps(update_payload),
            headers={"Content-Type": "application/json"}
        )
        assert put_response.status == 200
        put_body = put_response.json()
        assert put_body["id"] == object_id
        assert put_body["name"] == "Apple MacBook Pro 16 Updated"
        assert put_body["data"]["price"] == 2049.99  # Updated price
        assert put_body["data"]["color"] == "silver"  # New field added

        browser.close()