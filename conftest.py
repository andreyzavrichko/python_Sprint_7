import uuid

import allure
import pytest
import requests

from constants import CREATE_COURIER_URL, LOGIN_COURIER_URL, CREATE_ORDER_URL
from data.data_generator import get_order_body
from models.courier_models import CreateCourierRequest


@pytest.fixture
@allure.title("Создать и удалить уникального курьера")
def unique_courier():
    unique_id = str(uuid.uuid4())[:8]
    courier_data = CreateCourierRequest(
        login=f"courier_{unique_id}",
        password=f"pass_{unique_id}",
        firstName=f"Test_{unique_id}"
    )

    headers = {"Content-Type": "application/json"}
    requests.post(CREATE_COURIER_URL, json=courier_data.to_dict(), headers=headers)

    login_response = requests.post(
        LOGIN_COURIER_URL,
        json={"login": courier_data.login, "password": courier_data.password},
        headers=headers
    )
    courier_id = login_response.json().get("id") if login_response.status_code == 200 else None

    yield courier_data

    if courier_id:
        requests.delete(f"{CREATE_COURIER_URL}/{courier_id}")


@pytest.fixture
@allure.title("Создать заказ")
def created_order():
    order_data = get_order_body()
    headers = {"Content-Type": "application/json"}
    response = requests.post(CREATE_ORDER_URL, json=order_data.to_dict(), headers=headers)

    yield response.json()
