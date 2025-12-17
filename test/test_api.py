import requests
import sys

def test_api():
    base_url = "http://localhost:8000"
    print("Testing API...")

    # 1. Store
    payload = {
        "raw_value": "api_test_memory",
        "tags": ["api"],
        "origin": "test_script"
    }
    try:
        resp = requests.post(f"{base_url}/store_context", json=payload)
        resp.raise_for_status()
        print(f"Store Response: {resp.json()}")
    except Exception as e:
        print(f"Store Failed: {e}")

    # 2. Retrieve
    payload = {"search_tags": ["api"]}
    try:
        resp = requests.post(f"{base_url}/retrieve_context", json=payload)
        resp.raise_for_status()
        print(f"Retrieve Response: {resp.json()}")
    except Exception as e:
        print(f"Retrieve Failed: {e}")

if __name__ == "__main__":
    test_api()
