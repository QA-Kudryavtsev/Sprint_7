import pytest
import allure
import requests
from data.urls import BASE_URL, CREATE_ORDER


class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_colors(self, color):
        payload = {
            "firstName": "Test",
            "lastName": "User",
            "address": "Test Street",
            "metroStation": 5,
            "phone": "+79999999999",
            "rentTime": 3,
            "deliveryDate": "2024-01-01",
            "comment": "Test",
            "color": color
        }

        response = requests.post(BASE_URL + CREATE_ORDER, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()

    @allure.title("Создание заказа без поля color")
    def test_create_order_without_color_field(self):
        payload = {
            "firstName": "Test",
            "lastName": "User",
            "address": "Test Street",
            "metroStation": 5,
            "phone": "+79999999999",
            "rentTime": 3,
            "deliveryDate": "2024-01-01",
            "comment": "Test"
        }

        response = requests.post(BASE_URL + CREATE_ORDER, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()