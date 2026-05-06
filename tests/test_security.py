from utils.api_client import APIClient

def test_TC24_sql_injection():
    res = APIClient.post("/api/v1/cart/apply_offer", {
        "cart_value": 200,
        "user_id": "1=1",
        "restaurant_id": 1
    })

    assert res.status_code == 422
