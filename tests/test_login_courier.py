import requests
import pytest
import json
import allure

from helpers.register_courier import *
from helpers.login_courier import *
from constants.constants import *


class TestLoginCourier:
    @allure.title('Проверка успешной авторизации пользователя')
    def test_login_succesfull(self, test_courier):
        """
        Регистрируем пользователя, отправляем запрос на авторизацию, проверяем код и сообщение ответа.
        """
        payload = test_courier
        log = requests.post(Url.LOGIN_COURIER, data=payload)

        assert log.status_code == 200
        assert 'id' in log.text

    @allure.title('Проверка авторизации пользователя без заполнения одного из обязательных полей')
    @pytest.mark.parametrize('payload', User.EMPTY_FIELD)
    def test_login_without_data(self, payload):
        """
        Отправляем запрос на авторизацию без логина или пароля, проверяем код и сообщение ответа.
        """
        log = requests.post(Url.LOGIN_COURIER, data=payload)

        assert log.status_code == 400
        assert "Недостаточно данных для входа" in log.text

    @allure.title('Проверка авторизации пользователя с неправильным заполнением логина')
    def test_login_wrong(self):
        """
        Генерируем данные, отправляем запрос на авторизацию с несуществующим логином, проверяем код и cообщение ответа.
        """
        payload = create_courier()
        log = requests.post(Url.LOGIN_COURIER, data=payload)

        assert log.status_code == 404
        assert "Учетная запись не найдена" in log.text

    @allure.title('Проверка авторизации пользователя с неправильным заполнением пароля')
    def test_wrong_password(self, test_courier):
        """
        Регистрируем пользователя, отправляем запрос на авторизацию с неверным паролем, проверяем код и сообщение ответа.
        """
        payload = test_courier
        courier = password_wrong(payload)
        log = requests.post(Url.LOGIN_COURIER, data=courier)

        assert log.status_code == 404
        assert "Учетная запись не найдена" in log.text
