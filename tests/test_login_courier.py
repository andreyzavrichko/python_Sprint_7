import allure

from checks.login_checks import (
    check_valid_login,
    check_invalid_login,
    check_login_without_pass
)
from models.courier_models import LoginCourierRequest
from steps.login_api import send_post_request_login


@allure.feature("Login")
@allure.story("Login")
@allure.severity(allure.severity_level.CRITICAL)
class TestLoginCourier:

    @allure.title("Авторизация с валидными значениями")
    def test_valid_login(self, courier_for_login):
        courier_data, courier_id = courier_for_login

        login_data = LoginCourierRequest(
            login=courier_data.login,
            password=courier_data.password
        )
        response = send_post_request_login(login_data)
        check_valid_login(response, courier_id)

    @allure.title("Авторизация- невалидный логин")
    def test_invalid_login(self):
        data = LoginCourierRequest(
            login="invalid_login_xyz123",
            password="invalid_pass_xyz123"
        )
        response = send_post_request_login(data)
        check_invalid_login(response, "Учетная запись не найдена")

    @allure.title("Авторизация - невалидный пароль")
    def test_invalid_pass(self, courier_for_login):
        courier_data, _ = courier_for_login

        data = LoginCourierRequest(
            login=courier_data.login,
            password="wrong_password_123"
        )
        response = send_post_request_login(data)
        check_invalid_login(response, "Учетная запись не найдена")

    @allure.title("Авторизация - без пароля")
    def test_without_password(self, courier_for_login):
        courier_data, _ = courier_for_login

        data = LoginCourierRequest(
            login=courier_data.login,
            password=""
        )
        response = send_post_request_login(data)
        check_login_without_pass(response, "Недостаточно данных для входа")

    @allure.title("Авторизация - без логина")
    def test_without_login_field(self):
        data = LoginCourierRequest(
            login="",
            password="some_password_123"
        )
        response = send_post_request_login(data)
        check_login_without_pass(response, "Недостаточно данных для входа")
