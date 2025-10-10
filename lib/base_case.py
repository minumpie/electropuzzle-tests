import json

from requests import Response


class BaseCase:
    @staticmethod
    def get_cookie(response: Response, cookie_name):
        assert cookie_name in response.cookies, f"Отсутствуют cookie с именем {cookie_name} в последнем ответе!"
        return response.cookies[cookie_name]

    def update_cart_from_response(self, response: Response):
        try:
            response_as_dict = response.json()
        except json.JSONDecodeError:
            assert False, f"Ответ не в JSON формате! Текст ответа: {response.text}!"

        data = response_as_dict.get("data")
        if not isinstance(data, dict):
            print("В ответе нет объекта 'data' — пропускаем обновление корзины.")
            return

        product = data.get("product")
        if not product:
            print("В ответе нет информации о товаре — пропускаем обновление корзины.")
            return

        try:
            product_id = int(product["id"])
            price = float(product["price"])
            quantity = int(data["quantity"])
        except (KeyError, ValueError, TypeError):
            assert False, f"Некорректная структура данных продукта в ответе: {response.text}"

        if not hasattr(self, "cart"):
            self.cart = {}
        self.cart[product_id] = (price, quantity)

    def remove_from_cart(self, product_id: int):
        if hasattr(self, "cart") and product_id in self.cart:
            self.cart.pop(product_id)
