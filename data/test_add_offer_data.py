import pytest

test_add_offer_api_data = [
    pytest.param(
        {
            "restaurant_id": 1,
            "offer_type": "FLATX",
            "offer_value": 20,
            "customer_segment": ["p1"]
        },
        200,
        {"response_msg": "success"},
        id="TC16 Add offer +ve flow"
    ),

    pytest.param(
        {
            "restaurant_id": 1,
            "offer_type": "INVALID",
            "offer_value": 20,
            "customer_segment": ["p1"]
        },
        400,
        None,
        id="TC18 Invalid offer type"
    ),

    pytest.param(
        {
            "restaurant_id": 1,
            "offer_type": "FLATX",
            "offer_value": -10,
            "customer_segment": ["p1"]
        },
        400,
        None,
        id="TC_19 Negative offer value"
    ),

    pytest.param(
        {
            "restaurant_id": 1,
            "offer_type": "FLATX",
            "offer_value": 10,
            "customer_segment": []
        },
        400,
        None,
        id="TC17 Blank segment"
    )

]
