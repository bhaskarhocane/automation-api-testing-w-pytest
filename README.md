# API Testing Assignment

This project includes:
- FastAPI mock server
- API automation using pytest + requests
- Data-driven test cases
- HTML reporting using pytest-html

---

# Setup

## Clone Repo

```bash
git clone https://github.com/bhaskarhocane/automation-api-testing-w-pytest.git    
cd automation-api-testing-w-pytest
```

## Create Virtual Env
```bash
python -m venv venv   
source venv/bin/activate
```

## Install Dependencies
```md
pip install -r requirements.txt
```

---

## Problem Statement
![Problem Statement](screenshots/problem_statement.png)


# Run FastAPI Server

uvicorn main:app

[Open Swagger](http://127.0.0.1:8000/docs)

![Swagger UI](screenshots/swagger.png)

---

# Mocked APIs 

## User Segment
```bash
GET /api/v1/user_segment?user_id=1
```

## Create Offer

```bash
POST /api/v1/offer

{
  "restaurant_id": 1,
  "offer_type": "FLATX",
  "offer_value": 10,
  "customer_segment": ["p1"]
}
```

## Apply Offer
```bash
POST /api/v1/cart/apply_offer

{
  "cart_value": 200,
  "user_id": 1,
  "restaurant_id": 1
}
```


---
# [Testcases](https://docs.google.com/spreadsheets/d/1x6KmAz66AIWL-aQRiS6s_rlv2o9U9FMOZMUizfjtQ-k/edit?usp=sharing)  

---

# 🧪 Run Tests
```bash
pytest -v
```

## HTML Report
```
pytest --html=report.html --self-contained-html
```

Open report.html in browser

![Test Report](screenshots/test_report.png)

---

## 📁 Project Structure

```bash
api_automation_testing_pytest/
│
├── tests/                                        # All test files
│   ├── test_apply_offer.py
│   ├── test_add_offers.py
│   ├── test_contract.py
│   ├── test_api_contract
│
├── utils/                                        # Reusable helpers
│   ├── api_client.py
│   ├── config.py
│
├── data/                                         # Test data 
│   ├── test_add_offer_data.py
│
├── mock_server/                                  # FastAPI app
│   ├── main.py
│
├── screenshots/                                  # README images
│
├── reports/                                      # Generated reports
│
├── requirements.txt
├── pytest.ini
├── README.md
└── .gitignore

```
# Coverage

- Flat discount
- Percentage discount
- Segment logic
- Edge cases (100%, >cart)
- Negative cases (400, 422 errors)
