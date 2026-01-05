import requests
import json
from extensions import keys


class APIException(Exception):
    pass

class  СourseConvertion:
    @staticmethod
    def get_price(quote: str, base: str, amount: str):

        if quote == base:
            raise APIException(f'Невозможно перевести одинаковые валюты {base}.')

        try:
            quote_ticker = keys[quote]
        except KeyError:
            raise APIException(f'Не удалось обработать валюту {quote}')

        try:
            base_ticker = keys[base]
        except KeyError:
            raise APIException(f'Не удалось обработать валюту {base}')

        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Количество должно быть положительным числом")
        except ValueError:
            raise APIException(f'Некорректное количество: {amount}. Введите число.')

        r = requests.get(f'https://v6.exchangerate-api.com/v6/67c78fb45232b8ae078714a3/latest/{quote_ticker}')
        text = json.loads(r.content)

        total_base = text["conversion_rates"][base_ticker] * float(amount)

        return total_base