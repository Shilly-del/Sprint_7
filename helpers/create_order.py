import allure
from constants.constants import Order


@allure.step('Метод подставляет в пейлоад варианты выбора цветов')
def create_order_color(color):
    payload = Order.PAYLOAD
    payload['color'] = color
    return payload
