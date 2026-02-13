import allure


@allure.step("Проверить создание заказа")
def check_create_order(response):
    assert response.status_code == 201, f"Ожидается 201, пришло {response.status_code}"
    assert response.json().get("track") is not None, "Ожидается 'track' field"


@allure.step("Проверить получение заказа по Track")
def check_get_order(response, track):
    assert response.status_code == 200, f"Ожидается 200, пришло {response.status_code}"
    assert response.json().get("order", {}).get("track") == track


@allure.step("Проверить получение заказа без номера")
def check_get_order_without_track(response, message):
    assert response.status_code == 400, f"Ожидается 400, пришло {response.status_code}"
    assert response.json().get("message") == message


@allure.step("Проверить получение заказа - несуществующий номер")
def check_get_order_unreal_track(response, message):
    assert response.status_code == 404, f"Ожидается 404, пришло {response.status_code}"
    assert response.json().get("message") == message


@allure.step("Проверить ошибку принятия заказа без курьера")
def check_accept_order_without_courier(response, message):
    assert response.status_code == 400, f"Ожидается 400, пришло {response.status_code}"
    assert response.json().get("message") == message


@allure.step("Проверить ошибку принятия заказа неправильный номер")
def check_accept_order_unreal(response, message):
    assert response.status_code == 404, f"Ожидается 404, пришло {response.status_code}"
    assert response.json().get("message") == message


@allure.step("Проверить принятие заказа")
def check_accept_order(response):
    assert response.status_code == 200, f"Ожидается 200, пришло {response.status_code}"
    assert response.json().get("ok") is True, "Ожидается 'ok': true"
