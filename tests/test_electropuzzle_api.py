import pytest
from lib.my_requests import MyRequests
from lib.base_case import BaseCase
from lib.assertions import Assertions

class TestElectroPuzzleAPIPedals(BaseCase):
    cart = {}

    @pytest.fixture(scope="class")
    def setup_class(self):
        data = {
            "quantity": 1
        }

        response = MyRequests.post("/pedals/1/add-to-cart/", data = data)

        sessionid = self.get_cookie(response, "sessionid")

        self.update_cart_from_response(response)

        return {"sessionid": sessionid}

    def test_get_pedals_list(self):
        response = MyRequests.get("/pedals")

        Assertions.assert_code_status(response,200)

    def test_adding_pedals_cart(self, setup_class):
        data = {
            "quantity": 2
        }

        response = MyRequests.post("/pedals/2/add-to-cart/", data = data, cookies = {"sessionid" : setup_class["sessionid"]})

        Assertions.assert_code_status(response,201)
        Assertions.assert_json_value_by_name(response,"data")

        self.update_cart_from_response(response)
        Assertions.assert_cart_total_correct(response, self.cart)

    def test_change_pedals_cart(self, setup_class):
        data = {
            "quantity": 4
        }

        response = MyRequests.patch("/pedals/2/add-to-cart/", data=data, cookies={"sessionid": setup_class["sessionid"]})

        Assertions.assert_code_status(response,201)
        Assertions.assert_json_value_by_name(response,"data")

        self.update_cart_from_response(response)
        Assertions.assert_cart_total_correct(response, self.cart)

    def test_delete_pedals_cart(self, setup_class):
        response = MyRequests.delete("/pedals/2/add-to-cart/", cookies={"sessionid": setup_class["sessionid"]})

        Assertions.assert_code_status(response,200)
        Assertions.assert_json_value_by_name(response,"data")

        self.remove_from_cart(2)
        Assertions.assert_cart_total_correct(response, self.cart)
