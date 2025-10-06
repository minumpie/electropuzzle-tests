import requests
from lib.logger import logger

class MyRequests():
    @staticmethod
    def post(url: str, data: dict = None, headers: dict = None, cookies: dict = None, method: str = None):
        return MyRequests._send(url, data, headers, cookies, 'POST')

    @staticmethod
    def get(url: str, data: dict = None, headers: dict = None, cookies: dict = None, method: str = None):
        return MyRequests._send(url, data, headers, cookies, 'GET')

    @staticmethod
    def patch(url: str, data: dict = None, headers: dict = None, cookies: dict = None, method: str = None):
        return MyRequests._send(url, data, headers, cookies, 'PATCH')

    @staticmethod
    def delete(url: str, data: dict = None, headers: dict = None, cookies: dict = None, method: str = None):
        return MyRequests._send(url, data, headers, cookies, 'DELETE')

    @staticmethod
    def _send(url: str, data: dict, headers: dict, cookies: dict, method: str):

        url = f"https://electropuzzle.ru/api{url}"

        if headers is None:
            headers = {}
        if cookies is None:
            cookies = {}

        logger.add_request(url, data, headers, cookies, method)

        if method == 'GET':
            response = requests.get(url, params=data, headers=headers, cookies=cookies)
        elif method == 'POST':
            response = requests.post(url, data=data, headers=headers, cookies=cookies)
        elif method == 'PATCH':
            response = requests.patch(url, data=data, headers=headers, cookies=cookies)
        elif method == 'DELETE':
            response = requests.delete(url, data=data, headers=headers, cookies=cookies)
        else:
            raise Exception(f"Получен неверный HTTP метод '{method}'!")

        logger.add_response(response)

        return response