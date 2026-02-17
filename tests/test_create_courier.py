import uuid

import allure
import requests
from faker import Faker

from checks.courier_checks import (
    check_create_courier_without_login,
    check_create_double_courier,
    check_delete_unreal_courier, check_delete_courier
)
from conftest import try_delete_if_exists
from constants import LOGIN_COURIER_URL
from models.courier_models import CreateCourierRequest
from steps.courier_api import (
    send_post_request_create_courier,
    send_post_request_create_courier_without_login,
    delete_courier
)


@allure.feature("Courier")
@allure.story("Courier")
@allure.severity(allure.severity_level.CRITICAL)
class TestCreateCourier:

    @allure.title("Создание курьера - успешное с проверкой ok:true")
    def test_create_courier_success(self):
        unique_id = str(uuid.uuid4())[:8]

        courier_data = CreateCourierRequest(
            login=f"courier_{unique_id}",
            password=f"pass_{unique_id}",
            firstName=f"Test Courier {unique_id}"
        )
        response = send_post_request_create_courier(courier_data)

        assert response.status_code == 201, "Ожидался статус 201 при успешном создании"
        assert response.json().get("ok") is True, "В ответе должно быть ok: true"
        try_delete_if_exists(courier_data.login, courier_data.password)



    @allure.title("Создание курьера - без логина")
    def test_create_courier_without_login(self):
        fake = Faker()
        data = CreateCourierRequest(
            password=fake.password(),
            firstName=fake.first_name()
        )
        response = send_post_request_create_courier_without_login(data)
        check_create_courier_without_login(response)
        try_delete_if_exists(data.login, data.password)

    @allure.title("Создание курьера - без пароля")
    def test_create_courier_without_password(self):
        fake = Faker()
        unique_id = str(uuid.uuid4())[:8]
        data = CreateCourierRequest(
            login=f"test_{unique_id}",
            firstName=fake.first_name()
        )
        response = send_post_request_create_courier_without_login(data)
        check_create_courier_without_login(response)

    @allure.title("Создание курьера - уже существует")
    def test_create_courier_double(self, unique_courier):
        response = send_post_request_create_courier(unique_courier)
        check_create_double_courier(response)

    @allure.title("Удаление курьера - несуществующий ID")
    def test_delete_unreal_courier(self):
        response_delete = delete_courier(999999)
        check_delete_unreal_courier(response_delete)

    @allure.title("Удаление курьера")
    def test_delete_courier(self, unique_courier):
        login_response = requests.post(
            LOGIN_COURIER_URL,
            json={
                "login": unique_courier.login,
                "password": unique_courier.password
            }
        )
        courier_id = login_response.json()["id"]
        delete_response = delete_courier(courier_id)
        check_delete_courier(delete_response)
