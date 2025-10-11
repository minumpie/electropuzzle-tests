class Asserts:
    """ Класс для проверок и всего, связанного с ними """

    def assert_response_code(self, received):
        """Проверка, что в ответе мы получили нужный код 200 статус ОК"""
        if received != 200:
            raise AssertionError('Не верный код ответа. Получили: "{0}", Ожидали: "{1}"'
                                 .format(str(received), str(200))) from None