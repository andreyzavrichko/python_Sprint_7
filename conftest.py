import uuid

import allure
import pytest
import requests

from constants import CREATE_COURIER_URL, LOGIN_COURIER_URL, CREATE_ORDER_URL
from data.data_generator import get_order_body
from models.courier_models import CreateCourierRequest


@pytest.fixture
@allure.title("Создать и автоматически удалить уникального курьера")
def unique_courier():
    unique_id = str(uuid.uuid4())[:8]

    courier_data = CreateCourierRequest(
        login=f"courier_{unique_id}",
        password=f"pass_{unique_id}",
        firstName=f"Test_{unique_id}"
    )

    headers = {"Content-Type": "application/json"}
    create_resp = requests.post(
        CREATE_COURIER_URL,
        json=courier_data.to_dict(),
        headers=headers
    )

    if create_resp.status_code != 201:
        pytest.fail(f"Не удалось создать курьера для теста: {create_resp.text}")

    login_resp = requests.post(
        LOGIN_COURIER_URL,
        json={"login": courier_data.login, "password": courier_data.password},
        headers=headers
    )

    courier_id = None
    if login_resp.status_code == 200:
        courier_id = login_resp.json().get("id")


    yield {
        "data": courier_data,
        "id": courier_id,
        "login": courier_data.login,
        "password": courier_data.password
    }

    if courier_id:
        requests.delete(f"{CREATE_COURIER_URL}/{courier_id}")


@pytest.fixture
@allure.title("Создать заказ")
def created_order():
    order_data = get_order_body()
    headers = {"Content-Type": "application/json"}
    response = requests.post(CREATE_ORDER_URL, json=order_data.to_dict(), headers=headers)

    yield response.json()

def try_delete_if_exists(login: str | None, password: str | None = None):
    if not login:
        return
    try:
        resp = requests.post(LOGIN_COURIER_URL, json={"login": login, "password": password or "wrong"})
        if resp.status_code == 200 and "id" in resp.json():
            cid = resp.json()["id"]
            requests.delete(f"{CREATE_COURIER_URL}/{cid}")
    except:
        pass