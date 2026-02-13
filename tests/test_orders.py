import allure
import pytest
import requests

from constants import CREATE_ORDER_URL


@allure.feature("Order")
@allure.story("Order")
@allure.severity(allure.severity_level.CRITICAL)
class TestOrders:

    @pytest.mark.parametrize("first_name,last_name,address,metro_station,phone,rent_time,delivery_date,comment,color", [
        ("Аркадий", "Иванов", "dd, 14.", 4, "+7 800 355 35 35", 5, "2023-06-06", "Comment", ["BLACK"]),
        ("Эдуард", "Петров", "sds, 142apt.", 5, "+7 800 355 35 35", 5, "2023-06-06", "Comment", ["GREY"]),
        ("Александр", "Пушкин", "sds, 142apt.", 5, "+7 800 355 35 35", 5, "2023-06-06", "Comment", ["BLACK", "GREY"]),
        ("Антон", "Колотушкин", "aa, 142apt.", 6, "+7 800 355 35 35", 5, "2026-06-06", "Comment", []),
    ])
    @allure.title("Создание заказа")
    def test_create_orders(self, first_name, last_name, address, metro_station, phone,
                           rent_time, delivery_date, comment, color):
        headers = {"Content-Type": "application/json"}
        order_data = {
            "firstName": first_name,
            "lastName": last_name,
            "address": address,
            "metroStation": metro_station,
            "phone": phone,
            "rentTime": rent_time,
            "deliveryDate": delivery_date,
            "comment": comment,
            "color": color
        }

        response = requests.post(CREATE_ORDER_URL, json=order_data, headers=headers)

        assert response.status_code == 201, f"Ожидается 201, пришло {response.status_code}"
        assert response.json().get("track") is not None, "Ожидается поле 'track' в ответе"
