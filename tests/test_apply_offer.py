from utils.api_client import APIClient
from data.test_apply_offer_basic_data import test_data
import pytest


@pytest.mark.parametrize("offer,cart,expected", test_data)
def test_apply_offer_basic(offer_factory, offer, cart, expected):
    offer_factory(**offer)

    payload = {
        "cart_value": cart,
        "user_id": 1,
        "restaurant_id": 1
    }

    res = APIClient.post("/api/v1/cart/apply_offer", payload)

    assert res.status_code == 200
    assert res.json()["cart_value"] == expected
