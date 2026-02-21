import requests
import pytest
import json
import allure

from helpers.create_order import *
from constants.constants import *


class TestCreateOrder:
    @allure.title('Проверка создания заказа с различными вариантами выбора цветов самоката')
    @pytest.mark.parametrize('color', Order.COLORS)
    def test_create_order_colors(self, color):
        """
        Подставляем во все поля, кроме проверяемого валидные данные, последовательно проверяем все варианты выбора цветов. Проверяем код и сообщение ответа.
        """
        payload = create_order_color(color)
        r = requests.post(Url.CREATE_ORDER, json=payload)

        assert r.status_code == 201
        assert 'track' in r.text
