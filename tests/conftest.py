import os
import random
import string

import faker
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()
BASE_URL = "http://localhost:8000"
AUTH_LOGIN = "/auth/login/"
AIRPORT = "/airports/"
USERS = "/users/"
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


@pytest.fixture
def user(auth_headers, role: str = "passenger"):
    user_data = {
        "email": fake.email(),
        "password": fake.password(length=12),
        "full_name": fake.name(),
        "role": role
    }
    response = requests.post(
        f"{BASE_URL}{USERS}",
        json=user_data,
        headers=auth_headers,
        timeout=5
    )
    response.raise_for_status()
    user_created = response.json()
    yield user_created
    requests.delete(f"{BASE_URL}{USERS}/{user_created['id']}", headers=auth_headers, timeout=5)

def test_admin_token(admin_token):
    return admin_token


def test_airport(airport):
    print(airport)
