import requests
import random
import string
import allure

from constants.constants import Url
from helpers.register_courier import *


def get_courier_id(payload):
    # метод возвращает id курьера при авторизации
    r = requests.post(Url.LOGIN_COURIER, data=payload)
    courier_id = r.json()['id']
    return courier_id


def del_courier(id):
    # метод удаляет курьера по id
    payload = {'id': courier_id}
    url = f'{Url.DEL_COURIER}{courier_id}'
    r = requests.delete(url, data=payload)


@allure.step('Метод создаёт копию пейлоада с неправильным паролем')
def password_wrong(payload):
    courier = payload.copy()
    courier['password'] = f"{courier['password']}{random.randint(100, 999)}"
    return courier
