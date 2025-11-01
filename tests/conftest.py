import pytest
import os
from dotenv import load_dotenv
from lib.base_case import BaseCase
from src.utils.api.api_client import ApiClient
from src.utils.api.pedals_api import PedalsAPI

load_dotenv()


@pytest.fixture(scope="class")
def cart_setup():
    data = {
        "quantity": 1
    }

    response = ApiClient.request("/pedals/1/add-to-cart/", data=data)

    sessionid = BaseCase.get_cookie(response, "sessionid")

    ApiClient.request("/pedals/1/add-to-cart/", cookies={"sessionid": sessionid}, method="DELETE")

    return {"sessionid": sessionid}


@pytest.fixture(scope="session")
def base_url():
    """Фикстура для базового URL"""
    return os.getenv('BASE_URL', 'https://electropuzzle.ru/api')

@pytest.fixture(scope="function")
def pedals_api(base_url):
    """Фикстура для API клиента педалей"""
    return PedalsAPI(base_url)
