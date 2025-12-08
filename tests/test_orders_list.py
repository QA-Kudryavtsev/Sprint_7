import allure
import requests
from data.urls import BASE_URL, ORDERS_LIST


class TestOrdersList:

    @allure.title("Получение списка заказов")
    def test_orders_list_return_list(self):
        response = requests.get(BASE_URL + ORDERS_LIST)

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)