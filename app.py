import telebot
from config import TOKEN
from extensions import APIException, Converter, CURRENCIES


bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start", "help"])
def help_handler(message: telebot.types.Message):
    text = (
        "Привет! Я бот-конвертер валют.\n\n"
        "Отправь сообщение в формате:\n"
        "<из какой валюты> <в какую валюту> <количество>\n\n"
        "Например:\n"
        "евро доллар 10\n"
        "доллар рубль 5\n\n"
        "Посмотреть доступные валюты: /values"
    )
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=["values"])
def values_handler(message: telebot.types.Message):
    text = "Доступные валюты:\n"
    base_names = ["евро", "доллар", "рубль"]
    for name in base_names:
        code = CURRENCIES[name]
        text += f"- {name} ({code})\n"
    bot.send_message(message.chat.id, text)


@bot.message_handler(content_types=["text"])
def convert_handler(message: telebot.types.Message):
    try:
        parts = message.text.split()

        if len(parts) != 3:
            raise APIException(
                "Неверный формат.\n"
                "Правильно: <валюта_из> <валюта_в> <количество>\n"
                "Например: евро доллар 10"
            )

        base, quote, amount = parts

        total = Converter.get_price(base, quote, amount)

    except APIException as e:
        bot.reply_to(message, f"Ошибка ввода: {e}")
    except Exception as e:
        bot.reply_to(message, f"Неизвестная ошибка: {type(e).__name__}: {e}")
    else:
        text = f"{amount} {base} = {total:.4f} {quote}"
        bot.send_message(message.chat.id, text)


print("Бот запущен. Нажмите Ctrl+C для остановки.")
bot.polling(none_stop=True)