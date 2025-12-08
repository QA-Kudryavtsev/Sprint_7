import allure
import requests
from data.urls import BASE_URL, LOGIN_COURIER


class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_login_courier_success(self, courier):
        payload = {"login": courier["login"], "password": courier["password"]}

        response = requests.post(BASE_URL + LOGIN_COURIER, json=payload)

        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Ошибка при неверном пароле")
    def test_login_courier_wrong_password(self, courier):
        payload = {"login": courier["login"], "password": "incorrect"}

        response = requests.post(BASE_URL + LOGIN_COURIER, json=payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка при отсутствии обязательного поля password")
    @allure.description("Ожидаем 400, но сервер может вернуть 504 — это баг API")
    def test_login_courier_no_required_field(self, courier):
        payload = {"login": courier["login"]}

        response = requests.post(BASE_URL + LOGIN_COURIER, json=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Авторизация несуществующего курьера приводит к ошибке 404")
    def test_login_nonexistent_user(self):
        payload = {"login": "no_such_user_123", "password": "anypass"}

        response = requests.post(BASE_URL + LOGIN_COURIER, json=payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"