import requests
import pytest
import allure

from helpers.register_courier import *
from constants.constants import *


class TestRegisterCourier:
    @allure.title('Проверка успешной регистрации пользователя')
    def test_register_succesfull(self):
        """
        Регистрируем пользователя, проверяем код и тело ответа.
        """
        payload = create_courier()
        reg = requests.post(Url.REGISTER_COURIER, data=payload)

        assert reg.status_code == 201
        assert reg.text == '{"ok":true}'

        # удаление созданной записи после теста
        clear(payload)

    @allure.title('Проверка повторной регистрации пользователя')
    def test_register_repeat(self):
        """
        Регистрируем пользователя, отправляем новый запрос с теми же данными, проверяем код и сообщение ответа.
        """
        payload = create_courier()
        reg = requests.post(Url.REGISTER_COURIER, data=payload)
        reg = requests.post(Url.REGISTER_COURIER, data=payload)

        assert reg.status_code == 409
        assert "Этот логин уже используется. Попробуйте другой." in reg.text

        # удаление созданной записи после теста
        clear(payload)

    @allure.title('Проверка регистрации пользователя без заполнения обязательных полей')
    @pytest.mark.parametrize('payload', User.EMPTY_FIELD)
    def test_register_without_data(self, payload):
        """
        Проводим попытку регистрации пользователя без заполнения логина или пароля, проверяем код и сообщение ответа
        """
        reg = requests.post(Url.REGISTER_COURIER, data=payload)

        assert reg.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in reg.text
