import requests
import pytest
import json
import allure

from helpers.register_courier import *
from helpers.login_courier import *
from constants.constants import *


class TestOrderList:
    @allure.title('Проверка получения списка заказов')
    def test_order_list(self):
        """
        Проверяем получение списка заказов. Проверяем код и наличие ключа "orders" в ответе.
        """
        orders = requests.get(Url.ORDER_LIST)

        assert orders.status_code == 200
        assert "orders" in orders.json()
