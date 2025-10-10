import requests
import logging
#import curlify

class ApiClient():
    """
    Расширение стандартного клиента requests, добавление к нему логирования
    """
    def request(self, url, headers, data, method="POST"):
        """
        Обычный запрос
        Логировать или нет задается в файле .env
        :param method: метод, который мы используем (по умолчанию POST)
        :param url: путь на домене, по которому отправляем запрос
        :param headers: заголовок запроса
        :param data: тело запроса
        """

        try:
            req = requests.request(method, url, headers=headers, data=data)

            logging.info(curlify.to_curl(req.request))
            logging.info(req.text)

            return req
        except requests.exceptions.HTTPError as err:
            logging.info(err)