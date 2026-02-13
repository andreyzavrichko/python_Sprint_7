import allure


@allure.step("Проверить успешную авторизацию")
def check_valid_login(response, courier_id):
    assert response.status_code == 200, f"Ожидается 200, пришло {response.status_code}"
    assert response.json().get("id") == courier_id, f"Ожидается id {courier_id}"


@allure.step("Проверить авторизацию при невалидном логине")
def check_invalid_login(response, message):
    assert response.status_code == 404, f"Ожидается 404, пришло {response.status_code}"
    assert response.json().get("message") == message


@allure.step("Проверить авторизацию без пароля")
def check_login_without_pass(response, message):
    assert response.status_code == 400, f"Ожидается 400, пришло {response.status_code}"
    assert response.json().get("message") == message
