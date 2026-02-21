import pytest
from helpers.register_courier import *


@pytest.fixture()
def test_courier():

    payload = register_courier()

    yield payload

    clear(payload)
