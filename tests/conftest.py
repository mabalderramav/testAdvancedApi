import os
import string

import pytest, requests, faker
from dotenv import load_dotenv
import random

load_dotenv()
BASE_URL = "http://localhost:8000"
AUTH_LOGIN = "/auth/login/"
AIRPORT = "/airports/"
fake = faker.Faker()


@pytest.fixture(scope="session")
def admin_token() -> str:
    user = os.getenv("ADMIN_USER")
    password = os.getenv("ADMIN_PASSWORD")
    response = requests.post(f"{BASE_URL}{AUTH_LOGIN}",
                             data={"username": user, "password": password},
                             timeout=5)
    response.raise_for_status()
    return response.json()["access_token"]


@pytest.fixture
def auth_headers(admin_token):
    return {"Authorization": f"Bearer {admin_token}"}


@pytest.fixture
def airport(auth_headers):
    airport_data = {
        "iata_code": "".join(random.choices(string.ascii_uppercase, k=3)),
        "city": "LA PAZ",
        "country": fake.country_code()
    }

    response = requests.post(f"{BASE_URL}{AIRPORT}", json=airport_data, headers=auth_headers, timeout=5)
    response.raise_for_status()
    airport_response = response.json()
    yield airport_response
    requests.delete(f"{BASE_URL}{AIRPORT}/{airport_response['iata_code']}", headers=auth_headers, timeout=5)


def test_airport(airport):
    print(airport)
