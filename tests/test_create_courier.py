import uuid

import allure

from checks.courier_checks import (
    check_create_courier_without_login,
    check_create_double_courier,
    check_delete_unreal_courier
)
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
    def test_create_courier_success(self, unique_courier):
        assert unique_courier.login is not None
        assert unique_courier.password is not None
        assert unique_courier.firstName is not None

    @allure.title("Создание курьера - без логина")
    def test_create_courier_without_login(self):
        from faker import Faker
        fake = Faker()
        data = CreateCourierRequest(
            password=fake.password(),
            firstName=fake.first_name()
        )
        response = send_post_request_create_courier_without_login(data)
        check_create_courier_without_login(response)

    @allure.title("Создание курьера - без пароля")
    def test_create_courier_without_password(self):
        from faker import Faker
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

    @allure.title("Создание и удаление курьера")
    def test_delete_courier(self, unique_courier):
        assert unique_courier.login is not None
