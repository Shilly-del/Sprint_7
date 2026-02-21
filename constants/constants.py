class Url:
    BASE = 'https://qa-scooter.praktikum-services.ru'
    REGISTER_COURIER = f'{BASE}/api/v1/courier'
    LOGIN_COURIER = f'{BASE}/api/v1/courier/login'
    DEL_COURIER = f'{BASE}/api/v1/courier/'
    CREATE_ORDER = f'{BASE}/api/v1/orders'
    ORDER_LIST = f'{BASE}/api/v1/orders'


class Order:
    PAYLOAD = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2020-06-06",
        "comment": "Saske, come back to Konoha",
        "color": []
    }
    COLORS = [[], ['BLACK'], ['GREY'], ["BLACK", "GREY"]]


class User:
    EMPTY_FIELD = [{'login': '', 'password': 'password', 'firstName': 'first_name'}, {
        'login': 'login', 'password': '', 'firstName': 'first_name'}]
