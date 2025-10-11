import pytest
from lib.base_case import BaseCase
from src.utils.api.api_client import ApiClient


@pytest.fixture(scope="class")
def cart_setup():
    data = {
        "quantity": 1
    }

    response = ApiClient.request("/pedals/1/add-to-cart/", data=data)

    sessionid = BaseCase.get_cookie(response, "sessionid")

    ApiClient.request("/pedals/1/add-to-cart/", cookies={"sessionid": sessionid}, method="DELETE")

    return {"sessionid": sessionid}
