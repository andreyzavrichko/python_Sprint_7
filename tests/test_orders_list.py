import allure
import requests

from constants import LIST_ORDER_URL


@allure.feature("Orders")
@allure.story("Orders")
@allure.severity(allure.severity_level.CRITICAL)
class TestOrdersList:

    @allure.title("Получение списка заказов")
    def test_get_orders(self):
        headers = {"Content-Type": "application/json"}
        params = {"limit": 10}
        response = requests.get(LIST_ORDER_URL, params=params, headers=headers)

        assert response.status_code == 200, f"Ожидается 200, пришло {response.status_code}"
        orders = response.json().get("orders", [])
        assert len(orders) > 0, "Ожидается не пустой список"
        for order in orders:
            assert "track" in order, "В каждом заказе должно быть поле track"
