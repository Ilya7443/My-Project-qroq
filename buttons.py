# Файл содержит функции для создания и настройки клавиатур Telegram-бота:
# главного меню, авторизации и регистрации, управления историей запросов,
# а также кнопок для запуска приложений на компьютере.

from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from telebot.types import  InlineKeyboardMarkup, InlineKeyboardButton

# ========= Кнопка ИИ и получение отзывов =========
def menu_btn():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton(text='ИИ 🤖')
    btn2 = KeyboardButton(text='Открыть приложения 🗂')
    btn3 = KeyboardButton(text='Выключить ПК 🛑')
    btn4 = KeyboardButton(text='Перезагрузить ПК 🔁')
    btn5 = KeyboardButton(text='Выключить ПК через время ⏳')
    btn6 = KeyboardButton(text='Отменить выключение ПК через время ⛔️')
    btn7 = KeyboardButton(text='Спящий режим 💤')
    btn8 = KeyboardButton(text='Получить отзывы о ТГ боте ⭐')
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, row_width=2)
    return markup

# ========= Кнопка Авторизациии и регистрации =========
def register_menu_btn():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton(text='Авторизация 🔐')
    btn2 = KeyboardButton(text='Регистрация 🆕 ')
    markup.add(btn1, btn2, row_width=2)
    return markup

# ========= Кнопка удаление истории запросов =========
def delete_history_btn():
    markup = InlineKeyboardMarkup()
    btn = InlineKeyboardButton(text='Удаление всех сохраненых запросов в истории.', callback_data='clear_all_history')
    markup.add(btn)
    return markup

# ========= Кнопок для открытия приложений =========
APP = {
    'TGM': 'Telegram',
    'GLE': 'Google Chrome',
    'STM': 'Steam',
    'PRK': 'Проводник',
    'PYM': 'PyCharm',
    'ZON': 'Zona',
    'YMU': 'Яндекс Музыка'
}

def app_btn():
    markup = InlineKeyboardMarkup()
    buttons = []
    for key, value in APP.items():
        btn = InlineKeyboardButton(text=value, callback_data=f'app_{key}_{value}')
        buttons.append(btn)
    markup.add(*buttons)
    return markup
