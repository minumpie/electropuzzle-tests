import pytest
from lib.base_case import BaseCase
from lib.assertions import Assertions
from src.utils.assertions.assertions import Asserts
from src.utils.api.api_client import ApiClient


@pytest.mark.smoke
class TestElectroPuzzleAPIPedals(BaseCase):
    cart = {}

    def test_get_pedals_list(self):
        response = ApiClient.request("/pedals", method="GET")

        Assertions.assert_code_status(response, 200)

    def test_adding_pedals_cart(self, cart_setup):
        data = {
            "quantity": 2
        }

        response = ApiClient.request("/pedals/2/add-to-cart/", data=data,
                                     cookies={"sessionid": cart_setup["sessionid"]})

        Assertions.assert_code_status(response, 201)
        Assertions.assert_json_value_by_name(response, "data")

        self.update_cart_from_response(response)
        Assertions.assert_cart_total_correct(response, self.cart)

    def test_change_pedals_cart(self, cart_setup):
        data = {
            "quantity": 4
        }

        response = ApiClient.request("/pedals/2/add-to-cart/", data=data,
                                     cookies={"sessionid": cart_setup["sessionid"]},
                                     method="PATCH")

        Assertions.assert_code_status(response, 201)
        Assertions.assert_json_value_by_name(response, "data")

        self.update_cart_from_response(response)
        Assertions.assert_cart_total_correct(response, self.cart)

    def test_delete_pedals_cart(self, cart_setup):
        response = ApiClient.request("/pedals/2/add-to-cart/", cookies={"sessionid": cart_setup["sessionid"]},
                                     method="DELETE")

        Assertions.assert_code_status(response, 200)
        Assertions.assert_json_value_by_name(response, "data")

        self.remove_from_cart(2)
        Assertions.assert_cart_total_correct(response, self.cart)
