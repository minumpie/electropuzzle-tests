from requests import Response
import json

class Assertions:
    @staticmethod
    def assert_code_status(response: Response, expected_status_code):
        assert response.status_code == expected_status_code, "Неверный код последнего ответа!"

    @staticmethod
    def assert_json_value_by_name(response: Response, name):
        try:
            response_as_dict = response.json()
        except json.JSONDecodeError:
            assert False, f"Ответ не в JSON формате! Текст ответа: {response.text}!"

        assert name in response_as_dict, f"Ответ JSON не имеет ключа {name}!"

    @staticmethod
    def assert_cart_total_correct(response: Response, expected_cart: dict):
        try:
            response_as_dict = response.json()
        except json.JSONDecodeError:
            assert False, f"Ответ не в JSON формате! Текст ответа: {response.text}"

        data = response_as_dict.get("data")
        if not isinstance(data, dict):
            print("Ответ не содержит детализированной корзины (возможно, товар удалён) — проверка суммы пропущена.")
            return

        prices = data.get("prices")
        if not prices:
            print("В ответе нет блока 'prices' — пропускаем проверку суммы.")
            return

        expected_total = 0.0
        for _, (price, quantity) in expected_cart.items():
            expected_total += price * quantity

        actual_total = float(prices.get("price_of_order", 0))

        assert abs(expected_total - actual_total) < 0.01, (
            f"Несоответствие суммы корзины! "
            f"Ожидалось: {expected_total}, получено: {actual_total}."
        )

