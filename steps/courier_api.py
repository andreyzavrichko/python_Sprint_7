import allure
import requests

from constants import CREATE_COURIER_URL, LOGIN_COURIER_URL


@allure.step("Отправить запрос на создание курьера")
def send_post_request_create_courier(data):
    headers = {"Content-Type": "application/json"}
    response = requests.post(CREATE_COURIER_URL, json=data.to_dict(), headers=headers)
    return response


@allure.step("Отправить запрос на создание курьера без логина")
def send_post_request_create_courier_without_login(data):
    headers = {"Content-Type": "application/json"}
    response = requests.post(CREATE_COURIER_URL, json=data.to_dict(), headers=headers)
    return response


@allure.step("Получить ID курьера")
def get_id_courier(data):
    headers = {"Content-Type": "application/json"}
    response = requests.post(LOGIN_COURIER_URL, json=data.to_dict(), headers=headers)
    assert response.status_code == 200, f"Failed to get courier ID: {response.status_code}"
    return response.json().get("id")


@allure.step("Удалить курьера")
def delete_courier(courier_id):
    response = requests.delete(f"{CREATE_COURIER_URL}/{courier_id}")
    return response
