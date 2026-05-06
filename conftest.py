import pytest
from utils.api_client import APIClient

@pytest.fixture
def offer_factory():
    created_offers = []

    def _create_offer(**overrides):
        offer_payload = {
            "restaurant_id": 1,
            "offer_type": "FLATX",
            "offer_value": 10,
            "customer_segment": ["p1"]
        }

        offer_payload.update(overrides)

        print("offer_payload",offer_payload)

        response = APIClient.post("/api/v1/offer", offer_payload)
        assert response.status_code == 200

        created_offers.append(offer_payload)
        return offer_payload

    yield _create_offer
