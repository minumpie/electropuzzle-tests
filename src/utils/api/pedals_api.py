from src.utils.api.api_client import ApiClient
from src.data.data_requests import AddToCartRequest


class PedalsAPI(ApiClient):
    """API клиент для работы с педалями"""

    def get_pedals_list(self, method: str="GET"):
        endpoint = f"/pedals"

        self.request(url=endpoint, method=method)


    def add_to_cart(self, pedal_id: int=1, method: str="POST"):
        """
        Добавление педали в корзину

        Args:
            pedal_id: ID педали
            quantity: Количество (по умолчанию 1)

        Returns:
            AddToCartResponse: Ответ API
        """
        endpoint = f"/pedals/{pedal_id}/add-to-cart/"

        request_data = AddToCartRequest()

        self.request(url=endpoint, method=method, data=request_data.dict())
