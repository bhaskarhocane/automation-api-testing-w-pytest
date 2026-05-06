import pytest


test_apply_offer_api_contract_validation_data = [

    # Missing fields
    pytest.param({"user_id": 1, "restaurant_id": 1}, id="missing cart_value"),
    pytest.param({"cart_value": 200, "restaurant_id": 1}, id="missing user_id"),
    pytest.param({"cart_value": 200, "user_id": 1}, id="missing restaurant_id"),

    # Incorrect data types
    pytest.param({"cart_value": 200, "user_id": "one", "restaurant_id": 1}, id="user_id string"),
    pytest.param({"cart_value": 200, "user_id": 1, "restaurant_id": "one"}, id="restaurant string"),

    # Invalid structure
    pytest.param({"cart_value": None, "user_id": 1, "restaurant_id": 1}, id="cart null"),
    pytest.param({"cart_value": 200, "user_id": None, "restaurant_id": 1}, id="user null"),

]

test_add_offer_api_contract_validation_data = [

    # Missing fields
    pytest.param({"offer_type": "FLATX", "offer_value": 10, "customer_segment": ["p1"]}, id="missing restaurant_id"),
    pytest.param({"restaurant_id": 1, "offer_value": 10, "customer_segment": ["p1"]}, id="missing offer_type"),
    pytest.param({"restaurant_id": 1, "offer_type": "FLATX", "customer_segment": ["p1"]}, id="missing offer_value"),
    pytest.param({"restaurant_id": 1, "offer_type": "FLATX", "offer_value": 10}, id="missing segment"),

    # Incorrect data types
    pytest.param({"restaurant_id": "one", "offer_type": "FLATX", "offer_value": 10, "customer_segment": ["p1"]},
     id="restaurant_id string"),
    pytest.param({"restaurant_id": 1, "offer_type": 123, "offer_value": 10, "customer_segment": ["p1"]}, id="offer_type int"),
    pytest.param({"restaurant_id": 1, "offer_type": "FLATX", "offer_value": "ten", "customer_segment": ["p1"]},
     id="offer_value string"),
    pytest.param({"restaurant_id": 1, "offer_type": "FLATX", "offer_value": 10, "customer_segment": "p1"}, id="segment not list"),

]
