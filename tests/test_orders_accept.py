import allure

from checks.order_checks import (
    check_accept_order,
    check_accept_order_without_courier,
    check_accept_order_unreal
)
from steps.order_api import (
    get_order_id,
    send_post_request_accept_order,
    send_post_request_accept_order_without_courier, send_get_request_order
)


@allure.feature("Accept")
@allure.story("Accept")
@allure.severity(allure.severity_level.CRITICAL)
class TestOrdersAccept:

    @allure.title("Принять заказ")
    def test_accept_orders(self, created_order, existing_courier_credentials):
        track = created_order['track']
        response_order = send_get_request_order(track)
        order_id = get_order_id(response_order)

        courier_id = existing_courier_credentials['id']
        accept = send_post_request_accept_order(order_id, courier_id)
        check_accept_order(accept)

    @allure.title("Принять заказ - без курьера")
    def test_accept_orders_without_courier(self, created_order):
        track = created_order['track']
        response_order = send_get_request_order(track)
        order_id = get_order_id(response_order)

        accept = send_post_request_accept_order_without_courier(order_id)
        check_accept_order_without_courier(accept, "Недостаточно данных для поиска")

    @allure.title("Принять заказ - неправильный номер заказа")
    def test_accept_orders_invalid_number(self, existing_courier_credentials):
        courier_id = existing_courier_credentials['id']
        accept = send_post_request_accept_order(99999999, courier_id)
        check_accept_order_unreal(accept, "Заказа с таким id не существует")

    @allure.title("Принять заказ - неправильный ID курьера")
    def test_accept_orders_invalid_id(self, created_order):
        from steps.order_api import send_get_request_order
        track = created_order['track']
        response_order = send_get_request_order(track)
        order_id = get_order_id(response_order)

        accept = send_post_request_accept_order(order_id, 99999999)
        check_accept_order_unreal(accept, "Курьера с таким id не существует")
