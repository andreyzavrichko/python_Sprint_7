import allure
import pytest
import requests

from constants import CREATE_ORDER_URL
from data.orders_test_data import ORDER_CREATE_DATA


@allure.feature("Order")
@allure.story("Order")
@allure.severity(allure.severity_level.CRITICAL)
class TestOrders:

    @pytest.mark.parametrize("order_data", ORDER_CREATE_DATA, ids=[
        "black scooter",
        "grey scooter",
        "both colors",
        "no color + future date"
    ])
    @allure.title("Создание заказа → статус 201 + track в ответе")
    def test_create_orders(self, order_data):
        headers = {"Content-Type": "application/json"}

        response = requests.post(
            CREATE_ORDER_URL,
            json=order_data,
            headers=headers
        )

        assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"
        assert "track" in response.json(), "В ответе отсутствует поле 'track'"