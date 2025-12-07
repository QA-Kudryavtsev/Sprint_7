import random
import string
import requests
from data.urls import BASE_URL, CREATE_COURIER


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def register_new_courier_and_return_login_password():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(BASE_URL + CREATE_COURIER, data=payload)

    if response.status_code == 201:
        return login, password, first_name
    else:
        return []