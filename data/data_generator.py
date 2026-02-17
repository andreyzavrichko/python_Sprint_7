import random
import string

import allure
import requests
from faker import Faker

from models.courier_models import CreateCourierRequest, LoginCourierRequest
from models.order_models import OrderRequest

fake = Faker()


@allure.step("Сгенерировать рандомную строку")
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string


@allure.step("Зарегистрировать нового курьера")
def register_new_courier_and_return_login_password():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', json=payload)

    if response.status_code == 201:
        return [login, password, first_name]

    return []


@allure.step("Сгенерировать курьера")
def get_courier():
    return CreateCourierRequest(
        login=fake.user_name(),
        password=fake.password(),
        firstName=fake.first_name()
    )


@allure.step("Сгенерировать курьера без авторизации")
def get_courier_without_login():
    return CreateCourierRequest(
        password=fake.password(),
        firstName=fake.first_name()
    )


@allure.step("Получить валидные креды")
def get_valid_login():
    return LoginCourierRequest(
        login="andrey1",
        password="12345"
    )


@allure.step("Получить невалидные креды")
def get_invalid_login():
    return LoginCourierRequest(
        login="dd",
        password="dd"
    )


@allure.step("Получить невалидный пароль")
def get_invalid_pass_login():
    return LoginCourierRequest(
        login="andrey1",
        password="dd"
    )


@allure.step("Получить креды без пароля")
def get_without_pass_login():
    return LoginCourierRequest(
        login="andrey1",
        password=""
    )


@allure.step("Получить тело заказа")
def get_order_body():
    return OrderRequest(
        firstName=fake.first_name(),
        lastName=fake.last_name(),
        address=fake.address(),
        metroStation=4,
        phone=str(fake.phone_number()),
        rentTime=5,
        deliveryDate="2023-10-08",
        comment=fake.name(),
        color=["BLACK"]
    )
