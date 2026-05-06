import requests
from utils.config import BASE_URL

class APIClient:

    @staticmethod
    def post(endpoint, payload):
        url = f"{BASE_URL}{endpoint}"
        response = requests.post(url, json=payload)
        return response

    @staticmethod
    def get(endpoint, params=None):
        url = f"{BASE_URL}{endpoint}"
        response = requests.get(url, params=params)
        return response