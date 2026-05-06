import pytest


from utils.api_client import APIClient
from data.test_api_contract_validation_data import *


@pytest.mark.parametrize("payload", test_add_offer_api_contract_validation_data)
def test_add_offer_api_contract_validation(payload):
    response = APIClient.post("/api/v1/offer", payload)
    assert response.status_code == 422


@pytest.mark.parametrize("payload", test_apply_offer_api_contract_validation_data)
def test_apply_offer_api_contract_validation(payload):
    response = APIClient.post("/api/v1/cart/apply_offer", payload)

    assert response.status_code == 422
