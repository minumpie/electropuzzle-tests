import requests
import logging
import curlify


class ApiClient():
    """
    Расширение стандартного клиента requests, добавление к нему логирования
    """

    @staticmethod
    def request(url, headers=None, data=None, cookies=None, method="POST"):
        """
        Обычный запрос
        Логировать или нет задается в файле .env
        :param method: метод, который мы используем (по умолчанию POST)
        :param url: путь на домене, по которому отправляем запрос
        :param headers: заголовок запроса
        :param data: тело запроса
        :param data: переданные cookie
        """

        url = f"https://electropuzzle.ru/api{url}"

        if headers is None:
            headers = {}
        if cookies is None:
            cookies = {}

        try:
            req = requests.request(method, url, headers=headers, data=data, cookies=cookies)

            logging.info(curlify.to_curl(req.request))
            logging.info(req.text)

            return req
        except requests.exceptions.HTTPError as err:
            logging.info(err)
