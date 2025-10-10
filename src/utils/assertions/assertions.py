class Asserts:
    """ Класс для проверок и всего, связанного с ними """

    def __init__(self):
        self.soft_asserts = []

    def verify_soft_asserts(self):
        """ Метод для проверки всех накопленных софт-ассертов """
        if self.soft_asserts:
            raise AssertionError('Найдены ошибки:\n' + '\n'.join(self.soft_asserts))

    def assert_response_code(self, received):
        """Проверка, что в ответе мы получили нужный код 200 статус ОК"""
        if received != 200:
            raise AssertionError('Не верный код ответа. Получили: "{0}", Ожидали: "{1}"'
                                 .format(str(received), str(200))) from None