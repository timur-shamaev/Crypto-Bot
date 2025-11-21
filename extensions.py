import requests
import json


CURRENCIES = {
    "евро": "EUR",
    "доллар": "USD",
    "рубль": "RUB",
    "eur": "EUR",
    "usd": "USD",
    "rub": "RUB",
}


class APIException(Exception):
    """Собственное исключение для ошибок пользователя."""
    pass


class Converter:
    @staticmethod
    def get_price(base: str, quote: str, amount: str) -> float:
        """
        base  — из какой валюты (имя, которое пишет пользователь)
        quote — в какую валюту (имя, которое пишет пользователь)
        amount — количество (строка, которую нужно преобразовать в число)
        """
        base = base.lower()
        quote = quote.lower()

        if base == quote:
            raise APIException("Невозможно перевести одинаковые валюты. Укажите разные валюты.")

        if base not in CURRENCIES:
            raise APIException(f"Валюта '{base}' не поддерживается. Используйте команду /values.")

        if quote not in CURRENCIES:
            raise APIException(f"Валюта '{quote}' не поддерживается. Используйте команду /values.")

        # проверяем amount
        try:
            amount_value = float(amount.replace(",", "."))  # на всякий случай поддержим запятую
        except ValueError:
            raise APIException(f"Не удалось обработать количество '{amount}'. Нужно ввести число.")

        if amount_value <= 0:
            raise APIException("Количество должно быть числом больше нуля.")

        base_code = CURRENCIES[base]
        quote_code = CURRENCIES[quote]

        url = f"https://api.exchangerate.host/convert?from={base_code}&to={quote_code}&amount={amount_value}"

        try:
            response = requests.get(url, timeout=10)
        except requests.RequestException as e:
            raise APIException(f"Ошибка при обращении к API обмена валют: {e}")

        if response.status_code != 200:
            raise APIException(f"API вернул неожиданный статус: {response.status_code}")

        try:
            data = json.loads(response.text)
        except json.JSONDecodeError:
            raise APIException("Не удалось разобрать ответ сервера (ошибка JSON).")

        if "result" not in data or data["result"] is None:
            raise APIException("Не удалось получить курс для указанных валют.")

        return float(data["result"])