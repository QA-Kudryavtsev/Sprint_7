import allure
import requests
from data.urls import BASE_URL, CREATE_COURIER, LOGIN_COURIER
from helpers.courier_generator import generate_random_string


class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    @allure.description("Проверяем, что курьера можно создать и сервер возвращает ok: true")
    def test_create_courier_success(self):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }

        response = requests.post(BASE_URL + CREATE_COURIER, data=payload)

        assert response.status_code == 201
        assert response.json()["ok"] is True

        login_resp = requests.post(
            BASE_URL + LOGIN_COURIER,
            json={"login": payload["login"], "password": payload["password"]}
        )
        courier_id = login_resp.json().get("id")
        requests.delete(f"{BASE_URL}{CREATE_COURIER}/{courier_id}")

    @allure.title("Нельзя создать двух одинаковых курьеров")
    @allure.description("Повторное создание курьера с тем же логином приводит к ошибке 409")
    def test_create_same_courier_twice(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)

        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }

        requests.post(BASE_URL + CREATE_COURIER, data=payload)
        second_response = requests.post(BASE_URL + CREATE_COURIER, data=payload)

        assert second_response.status_code == 409
        assert second_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

        # Cleanup
        login_resp = requests.post(
            BASE_URL + LOGIN_COURIER,
            json={"login": login, "password": password}
        )
        courier_id = login_resp.json().get("id")
        requests.delete(f"{BASE_URL}{CREATE_COURIER}/{courier_id}")

    @allure.title("Создание курьера без обязательных полей вызывает ошибку")
    def test_create_courier_without_required_fields(self):
        payload = {"login": generate_random_string(10)}

        response = requests.post(BASE_URL + CREATE_COURIER, data=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"