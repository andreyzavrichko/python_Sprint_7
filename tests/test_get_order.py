import allure

from checks.order_checks import (
    check_create_order,
    check_get_order,
    check_get_order_without_track,
    check_get_order_unreal_track
)
from data.data_generator import get_order_body
from steps.order_api import (
    send_post_request_create_order,
    get_track_order,
    send_get_request_order,
    send_get_request_order_without_number
)


@allure.feature("Order")
@allure.story("Order")
@allure.severity(allure.severity_level.CRITICAL)
class TestGetOrder:

    @allure.title("Получить заказ по его номеру")
    def test_get_order(self):
        data = get_order_body()
        response = send_post_request_create_order(data)
        check_create_order(response)
        track = get_track_order(response)
        response_order = send_get_request_order(track)
        check_get_order(response_order, track)

    @allure.title("Получить заказ по его номеру - без номера")
    def test_get_order_without_number(self):
        response_order = send_get_request_order_without_number()
        check_get_order_without_track(response_order, "Недостаточно данных для поиска")

    @allure.title("Получить заказ по его номеру - несуществующий номер")
    def test_get_order_unreal_number(self):
        response_order = send_get_request_order(555554)
        check_get_order_unreal_track(response_order, "Заказ не найден")
