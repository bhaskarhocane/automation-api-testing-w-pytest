from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI()

# ---- Temp DB ---- #
offers_db: List[Dict] = []
user_segment_mock = {
    1: "p1",
    2: "p2",
    3: "p3"
}

# ---- Models ---- #
class Offer(BaseModel):
    restaurant_id: int
    offer_type: str  # FLATX or FLATX_PERCENT
    offer_value: float
    customer_segment: List[str]

class CartRequest(BaseModel):
    cart_value: float
    user_id: int
    restaurant_id: int

# ---- Mock: Get User Segment ---- #
@app.get("/api/v1/user_segment")
def get_user_segment(user_id: int):
    if user_id not in user_segment_mock:
        return HTTPException(status_code=404, detail={})
    return {"segment": user_segment_mock[user_id]}

# ---- Add Offer ---- #
@app.post("/api/v1/offer")
def add_offer(offer: Offer):

    if offer.offer_type not in ["FLATX", "FLATX_PERCENT"]:
        raise HTTPException(status_code=400, detail="Invalid offer type")

    if offer.offer_value < 0:
        raise HTTPException(status_code=400, detail="Invalid offer value")

    if offer.customer_segment == []:
        raise HTTPException(status_code=400, detail="Empty customer segment value")

    offers_db.clear()
    offers_db.append(offer.dict())
    return {"response_msg": "success"}

# ---- Apply Offer ---- #
@app.post("/api/v1/cart/apply_offer")
def apply_offer(cart: CartRequest):
    segment_data = get_user_segment(cart.user_id)

    if "segment" not in segment_data:
        return {"cart_value": cart.cart_value}

    user_segment = segment_data["segment"]

    applicable_offers = [
        o for o in offers_db
        if o["restaurant_id"] == cart.restaurant_id
        and user_segment in o["customer_segment"]
    ]

    if not applicable_offers:
        return {"cart_value": cart.cart_value}

    final_price = cart.cart_value

    for offer in applicable_offers:
        if offer["offer_type"] == "FLATX":
            discounted = cart.cart_value - offer["offer_value"]
        elif offer["offer_type"] == "FLATX_PERCENT":
            discounted = cart.cart_value * (1 - offer["offer_value"] / 100)

        final_price = min(final_price, discounted)

    final_price = max(0, round(final_price, 2))

    return {"cart_value": final_price}


import uvicorn
if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)