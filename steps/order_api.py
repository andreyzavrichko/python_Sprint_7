import allure
import requests

from constants import CREATE_ORDER_URL, GET_ORDER_URL, ACCEPT_ORDER_URL


@allure.step("Отправить запрос на создание заказа")
def send_post_request_create_order(data):
    headers = {"Content-Type": "application/json"}
    response = requests.post(CREATE_ORDER_URL, json=data.to_dict(), headers=headers)
    return response


@allure.step("Получить Track заказа")
def get_track_order(response):
    return response.json().get("track")


@allure.step("Отправить запрос на получение заказа по Track")
def send_get_request_order(track):
    headers = {"Content-Type": "application/json"}
    params = {"t": track}
    response = requests.get(GET_ORDER_URL, params=params, headers=headers)
    return response


@allure.step("Отправить запрос на получение заказа без номера")
def send_get_request_order_without_number():
    headers = {"Content-Type": "application/json"}
    params = {"t": ""}
    response = requests.get(GET_ORDER_URL, params=params, headers=headers)
    return response


@allure.step("Получить заказа по ID")
def get_order_id(response):
    return response.json().get("order", {}).get("id")


@allure.step("Отправить запрос на принятие заказа")
def send_post_request_accept_order(order_id, courier_id):
    headers = {"Content-Type": "application/json"}
    params = {"courierId": courier_id}
    response = requests.put(f"{ACCEPT_ORDER_URL}/{order_id}", params=params, headers=headers)
    return response


@allure.step("Отправить запрос на принятие заказа - без курьера")
def send_post_request_accept_order_without_courier(order_id):
    headers = {"Content-Type": "application/json"}
    response = requests.put(f"{ACCEPT_ORDER_URL}/{order_id}", headers=headers)
    return response
