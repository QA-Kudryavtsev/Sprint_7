import pytest
import requests
from helpers.courier_generator import register_new_courier_and_return_login_password
from data.urls import BASE_URL, CREATE_COURIER, LOGIN_COURIER


@pytest.fixture
def courier():
    login, password, first_name = register_new_courier_and_return_login_password()

    login_resp = requests.post(
        BASE_URL + LOGIN_COURIER,
        json={"login": login, "password": password}
    )
    courier_id = login_resp.json().get("id")

    yield {
        "login": login,
        "password": password,
        "firstName": first_name,
        "id": courier_id
    }

    if courier_id:
        requests.delete(f"{BASE_URL}{CREATE_COURIER}/{courier_id}")
