import pytest
from lib.my_requests import MyRequests
from lib.base_case import BaseCase


@pytest.fixture(scope="class")
def cart_setup():
    data = {
        "quantity": 1
    }

    response = MyRequests.post("/pedals/1/add-to-cart/", data=data)

    sessionid = BaseCase.get_cookie(response, "sessionid")

    MyRequests.delete("/pedals/1/add-to-cart/", cookies={"sessionid": sessionid})

    return {"sessionid": sessionid}
