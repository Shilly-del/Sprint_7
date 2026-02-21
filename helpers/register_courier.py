import requests
import random
import string
import allure

from constants.constants import Url
from helpers.login_courier import *


@allure.step('Метод создаёт курьера и возвращает его данные')
def create_courier():
    # метод создаёт данные курьера
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    return payload


@allure.step('Метод создаёт курьера, регистрирует его и возвращает его данные для авторизации')
def register_courier():
    login_pass = create_courier()
    r = requests.post(Url.REGISTER_COURIER, data=login_pass)
    if r.status_code == 201:
        del login_pass["firstName"]
        return login_pass


@allure.step('Метод удаляет курьера по логин-пассу')
def clear(login_pass):
    courier_id = get_courier_id(login_pass)
    payload = {'id': courier_id}
    url = f'{Url.DEL_COURIER}{courier_id}'
    r = requests.delete(url, data=payload)
