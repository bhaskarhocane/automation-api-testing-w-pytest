import pytest

test_data = [
    pytest.param(
        {
            "offer_type": "FLATX",
            "offer_value": 10
        }, 200,
        190,
        id="TC1_FLATX"),

    pytest.param(
        {
            "offer_type": "FLATX_PERCENT",
            "offer_value": 10
        },
        200,
        180,
        id="TC2_FLATX_PERCENT"),

    pytest.param(
        {
            "offer_type": "FLATX",
            "offer_value": 100
        },
        50,
        0,
        id="TC9_Discount > cart"),

    pytest.param(
        {
            "offer_type": "FLATX_PERCENT",
            "offer_value": 100
        },
        200,
        0,
        id="TC10_100% discount"),

    pytest.param(
        {
            "offer_value": 20,
            "restaurant_id": 2
        },
        200,
        200,
        id="TC3_No offer segment"),

    pytest.param(
        {
            "offer_value": 20
        },
        0,
        0,
        id="TC6_Zero cart value"),

    pytest.param(
        {
            "offer_type": "FLATX_PERCENT",
            "offer_value": 150
        },
        200,
        0,
        id="TC11_% >100 discount"),

    pytest.param(
        {
            "offer_type": "FLATX_PERCENT",
            "offer_value": 12.5
        },
        200,
        175,
        id="TC12_% Decimal discount %"),

    pytest.param(
        {
            "offer_type": "FLATX_PERCENT",
            "offer_value": 10
        },
        199,
        179.1,
        id="TC_13_Rounding off total cart value"),
    pytest.param(
        {
            "offer_type": "FLATX_PERCENT",
            "offer_value": 10
        },
        190.5,
        171.45,
    id="TC_7_Cart value in decimal")
]
