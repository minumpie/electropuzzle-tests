import requests
import logging
import curlify


class ApiClient():
    """
    Расширение стандартного клиента requests, добавление к нему логирования
    """

    def __init__(self, base_url: str):
        self.base_url = base_url

    def request(self, url: str, method: str, **kwargs):
        """
        Обычный запрос
        Логировать или нет задается в файле .env
        :param method: метод, который мы используем (по умолчанию POST)
        :param url: путь на домене, по которому отправляем запрос
        **kwargs: остальные необходимые параметры для запроса
        """

        url = f'{self.base_url}{url}'

        try:
            response = requests.request(method, url, **kwargs)

            logging.info(curlify.to_curl(response.request))
            logging.info(response.text)

            return response
        except requests.exceptions.HTTPError as err:
            logging.info(err)
