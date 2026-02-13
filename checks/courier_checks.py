import allure


@allure.step("Проверить создание курьера")
def check_create_courier(response):
    assert response.status_code == 201, f"Ожидается 201, пришло {response.status_code}"
    assert response.json().get("ok") is True, "Ожидается 'ok': true"


@allure.step("Проверить ошибку создания курьера без логина")
def check_create_courier_without_login(response):
    assert response.status_code == 400, f"Ожидается 400, пришло {response.status_code}"
    assert response.json().get("message") == "Недостаточно данных для создания учетной записи"


@allure.step("Проверить ошибку создание курьера - логин уже используется")
def check_create_double_courier(response):
    assert response.status_code == 409, f"Ожидается 409, пришло {response.status_code}"
    assert response.json().get("message") == "Этот логин уже используется. Попробуйте другой."


@allure.step("Проверить удаление курьера")
def check_delete_courier(response):
    assert response.status_code == 200, f"Ожидается 200, пришло {response.status_code}"
    assert response.json().get("ok") is True, "Ожидается 'ok': true"


@allure.step("Проверить удаление несуществующего курьера")
def check_delete_unreal_courier(response):
    assert response.status_code == 404, f"Ожидается 404, пришло {response.status_code}"
    assert response.json().get("message") == "Курьера с таким id нет."
