import pytest
from data.test_add_offer_data import test_add_offer_api_data
from utils.api_client import APIClient


@pytest.mark.parametrize("payload, expected_status, expected_response", test_add_offer_api_data)
def test_add_offer_api(payload, expected_status, expected_response):
    response = APIClient.post("/api/v1/offer", payload)

    assert response.status_code == expected_status

    if expected_response:
        assert response.json() == expected_response
