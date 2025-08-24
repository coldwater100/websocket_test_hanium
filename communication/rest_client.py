# rest_client.py
import requests
from .config import BASE_URL

def test_get():
    r = requests.get(f"{BASE_URL}/hello")
    print("GET /hello:", r.json())

def test_post_data():
    payload = {"sensor": "temperature", "value": 25}
    r = requests.post(f"{BASE_URL}/data", json=payload)
    print("POST /data:", r.json())

def test_post_items():
    payload = {"id": "jetson01", "description": "test item from Jetson"}
    r = requests.post(f"{BASE_URL}/items", json=payload)
    print("POST /items:", r.json())
