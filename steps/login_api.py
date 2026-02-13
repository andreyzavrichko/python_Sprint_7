import allure
import requests

from constants import LOGIN_COURIER_URL


@allure.step("Отправить запрос на авторизацию с валидными значениями")
def send_post_request_login(data):
    headers = {"Content-Type": "application/json"}
    response = requests.post(LOGIN_COURIER_URL, json=data.to_dict(), headers=headers)
    return response
