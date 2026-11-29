from telebot import TeleBot # импортируем библиотеку <telebot> и класс библиотеки <TeleBot>
from telebot.types import Message, ReplyKeyboardRemove, CallbackQuery # Импортируем библиотеку <telebot.types> и классы библиотеки <Message, ReplyKeyboardRemove, CallbackQuery>
from dotenv import load_dotenv # импортируем библиотеку <dotenv> с функцией <load_dotenv>
import os # импортируем библиотеку <os>
from buttons import menu_btn, register_menu_btn, delete_history_btn, app_btn # импортируем из файла <buttons> функции которые были созданы в данном файле <menu_btn, register_menu_btn, delete_history_btn, app_users>
from func_ai import communication_groq # импортируем из файла <func_ai> функции которые были созданы в данном файле <communication_groq>
from db_grade import create_table_grade, save_grade_info, get_grade_info_db, create_table_history, save_history_info, get_history_by_chat_id, delete_history_info # импортируем из файла <db_grade> функции которые были созданы в данном файле <create_table_grade, save_users_info, get_users_info_db, create_table_history, save_history_info, get_history_by_chat_id, delete_history_info>
from get_db_users_data import create_table_users, authorization_users, register_users # импортируем из файла <get_db_users_data> функции которые были созданы в данном файле <create_table_users, authorization_users, register_users>
from func_app_users import open_telegram, open_steam, open_google, open_conductor, open_PyCharm, open_zona, open_yandex_music # импортируем из файла <func_app_users> функции которые были созданы в данном файле <open_telegram, open_steam, open_google, open_conductor, open_PyCharm, open_zona, open_yandex_music>
from func_settings import off_comp, reboot_comp, sleep_comp, turn_off_after_a_while, cancel_off_comp  # импортируем из файла <func_settings> функции которые были созданы в данном файле <off_comp, reboot_comp, sleep_comp, turn_off_after_a_while, cancel_off_comp>

load_dotenv() # Читаем файл .env и загружает данные в систему
token = os.getenv('TOKEN_BOT') # создаем переменную token используем и присваиваем ей значение TOKEN полученного из файла .env
bot = TeleBot(token) # создаем переменную bot и передаем классу TeleBot токен которые был получен из файла .env

create_table_users() # автоматическое создание таблицы users
create_table_grade() # автоматическое создание таблицы grade
create_table_history() # автоматическое создание таблицы history

# ================== Начать работу ==========================
@bot.message_handler(commands=['start', 'help', 'about', 'history']) # Создаем декаратор и указываем на что он будет реагировать на команды <start, help, about, history>
def commands(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    first_name = message.chat.first_name # создаем переменную first_name и присваиваем ей имя пользователя
    command = message.text # создаем переменную command и присваиваем ей текст который отправил пользователь
    if command == '/start': # если переменная command будет равняться команде </start> то запустить код ниже
        bot.send_message(chat_id, f'Здраствуйте {first_name} вас приветсвует ИИ бот 🤖.') # отправляем сообщение пользователю
        with open('tg-bot_image.jpg', mode='rb') as image: # открываем сохраненную фотографию в папке с проектом
            bot.send_photo(chat_id, image, caption=f''' 
<b>Привет {first_name} 👋\n\n
Как начать?
<b>Для начала необходимо пройти Регистрацию или Авторизацию, далее вы сможете выбрать действие ниже:</b>\n
1. ИИ 🤖 
2. Открыть приложения 🗂
3. Выключить ПК 🛑
4. Перезагрузить ПК 🔁
5. Выключить ПК через время ⏳
6. Отменить выключение ПК через время ⛔
7. Спящий режим 💤
8. Получить отзывы о ТГ боте ⭐\n
Команда: /grade для оценки ТГ бота\n
⚠️ Бот находится на стадии разбработки.</b>''', parse_mode="HTML", reply_markup=register_menu_btn()) # Отправляем фотографию с текстом пользователю с кнопками из файла <buttons> c функцией <register_menu_btn>

# ================== Техпподержка ==========================
    elif command == '/help': # иначе если переменная command будет равняться команде </help> то запускаем код ниже
        bot.send_message(chat_id, f'''
<b> Привет {first_name} 👋.
При нажатия на кнопку /start отобразаться инструкции по использованию ТГ бота.\n
💡 Есть вопросы, идеи или нашли ошибку? 
📩 Свяжитесь с разработчиком: @ilyush11k 
Или самостоятельно оставьте свой предложение по команде /grade</b>''', parse_mode="HTML") # отправляем соотвествующие сообщение пользователю

# ================== Инфо о боте ==========================
    elif command == '/about': # иначе если переменная command будет равняться команде </about> то запускаем код ниже
        bot.send_message(chat_id, f'''
<b>Привет {first_name} 👋 
Я ваш виртуальный помощник, готовый ответить на любые вопросы и помочь в решении задач.\n
Что я могу сделать для вас?</b> \n
- Ответить на вопросы по разным темам 📚  
- Помочь с написанием и редактированием текстов ✍️  
- Дать советы по программированию и технологиям 💻  
- Поддержать разговор и поделиться интересными фактами 🌟\n
<b>Также могу делать техническую часть:</b>\n 
- Я могу открывать приложения 🗂
- Выключать ПК/Ноутбук 🛑
- Перезагружать ПК/Ноутбук 🔁
- Выключать ПК/Ноутбук через некоторое время указанное вами в секундах ⏳
- Отменить выключение ПК/Ноутбука через некоторое время ⛔️
- Перевожу ПК/Ноутбук в спящий режим 💤''', parse_mode='HTML') # отправляем соотвествующие сообщение пользователю

# ================== История запросов ==========================
    elif command == '/history': # иначе если переменная command будет равняться команде </history> то запускаем код ниже
        history = get_history_by_chat_id(chat_id) # в переменную history присваиванием значение функции из файла <db_grade> функцию <get_history_by_chat_id> с передачей аргумента <chat_id>
        bot.send_message(chat_id, 'История последних 10 запрос:\n') # отправляем сообщение пользователю
        if history: # если есть данные в history то запускаем код ниже
            for value in history: # запускем цикл из переменной <history>
                history_info = f'''
ID: {value[0]}\n
ID чата: {value[1]}\n
Вопрос пользователя: {value[2]}\n
Ответ ИИ: {value[3]}\n
Дата и время запроса: {value[4]} по UTC+0 (GMT)''' # в переменная history_info будет равняться значения полученным из цикла по индексам
                bot.send_message(chat_id, text=history_info) # отправляем пользователю получение данные
            bot.send_message(chat_id, 'Хотите очистить историю?',reply_markup=delete_history_btn()) # отправляем отдельно сообщение с удаление данных с кнопкой из файла <buttons> c функцией <delete_history_btn>
        else: # если нету данных запускаем код ниже
            bot.send_message(chat_id, 'Не найдена история запросов ❌') # отправляем пользователю соотвествующий текст


# ================== Регистрация ==========================
@bot.message_handler(regexp='Регистрация 🆕') # Создаем декаратор и указываем на что он будет реагировать на кнопку <Регистрация 🆕>
def register_old_users(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Отправьте боту свой юзернейм (например, @username):', reply_markup=ReplyKeyboardRemove()) # отправляем соотвествующий текст пользователю с закрытием клавиатуры
    bot.register_next_step_handler(message, get_register_username) # регистрируем следующий шаг для взаимосвязи и передаем объект message с названием следующей функции

def get_register_username(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    username = message.text # создаем переменную username и присваиваем ей текст который отправил пользователь
    bot.send_message(chat_id, 'Укажите пароль:') # отправляем соотвествующий текст пользователю
    bot.register_next_step_handler(message, get_register_password, username) # регистрируем следующий шаг для взаимосвязи и передаем объект message с названием следующей функции и полученной информацией username

def get_register_password(message: Message, username): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    password = message.text # создаем переменную password и присваиваем ей текст который отправил пользователь
    user = register_users(chat_id, username, password) # создаем переменную user и присваиваем ей из файла <get_db_users_data> функцию <register_users> c передачей аргументов
    if user: # если данные успешно сохранены запускаем код ниже
        bot.send_message(chat_id, 'Регистрация пройдена успешна! ✅', reply_markup=menu_btn()) # отправляем соотвествующий текст пользователю с кнопками из файла <buttons> c функцией <menu_btn>
    else: # если данные уже ранее были сохранены отработает код ниже
        bot.send_message(chat_id, 'Ошибка при регистрации, username уже используется ❌', reply_markup=register_menu_btn()) # отправляем соотвествующий текст пользователю с кнопками из файла <buttons> c функцией <register_menu_btn>


# ================== Авторизация ==========================
@bot.message_handler(regexp='Авторизация 🔐') # Создаем декаратор и указываем на что он будет реагировать на кнопку <Авторизация 🔐>
def authorization_old_users(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Отправьте боту свой юзернейм (например, @username):', reply_markup=ReplyKeyboardRemove()) # отправляем соотвествующий текст пользователю с закрытием клавиатуры
    bot.register_next_step_handler(message, get_authorization_username) # регистрируем следующий шаг для взаимосвязи и передаем объект message с названием следующей функции

def get_authorization_username(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    username = message.text # создаем переменную username и присваиваем ей текст который отправил пользователь
    bot.send_message(chat_id, 'Укажите пароль:') # отправляем соотвествующий текст пользователю
    bot.register_next_step_handler(message, get_authorization_password, username) # регистрируем следующий шаг для взаимосвязи и передаем объект message с названием следующей функции и полученной информацией username

def get_authorization_password(message: Message, username): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    password = message.text # создаем переменную password и присваиваем ей текст который отправил пользователь
    user = authorization_users(username, password) # # создаем переменную user и присваиваем ей из файла <get_db_users_data> функцию <authorization_users> c передачей аргументов
    if user: # если данные успешно найдены запускаем код ниже
        bot.send_message(chat_id, 'Авторизация пройдена успешно! ✅', reply_markup=menu_btn()) # отправляем соотвествующий текст пользователю с кнопками из файла <buttons> c функцией <menu_btn>
    else: # если данные не найдены или не верно указаны отработает код ниже
        bot.send_message(chat_id, 'Неверный username или пароль. Попробуйте снова ❌', reply_markup=register_menu_btn()) # отправляем соотвествующий текст пользователю с кнопками из файла <buttons> c функцией <register_menu_btn>



# ================== общение ==========================
@bot.message_handler(regexp='ИИ 🤖') # Создаем декаратор и указываем на что он будет реагировать на кнопку <ИИ 🤖>
def communication_users(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Что вас интересует?', reply_markup=ReplyKeyboardRemove()) # отправляем соотвествующий текст пользователю с закрытием клавиатуры
    bot.register_next_step_handler(message, func_communication) # регистрируем следующий шаг для взаимосвязи и передаем объект message с названием следующей функции

def func_communication(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    text = message.text # создаем переменную text и присваиваем ей текст который отправил пользователь
    if text.startswith('/'): # если в тексте будет отправлена команда со знаком </> отработает код ниже
        commands(message) # отработает функция <commands> и передаем объект message
    else: # если в текст не будет отправлена команда со знаком </> то отработает код ниже
        try: # блок кода, в котором выполняются операции, способные вызвать ошибку
            result = communication_groq(text) # в переменную <result> присваиваем из файла <func_ai> функцию <communication_groq> с передачей аргумента text
        except: # перехватывает возникшие исключения при ошибке
            result = 'По вашему запросу нечего не найдено.' # в переменную <result> присваиваем соотвествующий текст
        bot.send_message(chat_id, result) # отправляем текст которые был получен в переменную <result> пользователю
        bot.send_message(chat_id, 'Что вас еще интересует? Или выберите другу команду из меню') # отправляем текст пользователю
        bot.register_next_step_handler(message, func_communication) # регистрируем следующий шаг для взаимосвязи и передаем объект message для запуска этой же функции
        save_history_info(chat_id, text, result) # вызываем функцию <save_history_info> из файла <db_grade> и передаем соотвествующие аргументы.


# ================== Открыть приложения ==========================
@bot.message_handler(regexp='Открыть приложения 🗂') # Создаем декаратор и указываем на что он будет реагировать на кнопку <Открыть приложения 🗂>
def open_app_user(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Выберите приложения ниже:', reply_markup=app_btn()) # отправляем соотвествующий текст пользователю с кнопками из файла <buttons> c функцией <app_btn>

@bot.callback_query_handler(lambda call: 'app' in call.data) # Создаем декаратор и проверям нажата ли соотвествующая кнопка
def get_open_telegram(call: CallbackQuery): # создаение функции и передача сигналов о нажатии кнопки
    _, key, value = call.data.split('_')# создаем три переменны <_, key, value> в переменную <_> попадает app, в переменную <key> попадает соотвествующий префикс, в переменную <value> попадает соотвествующие название приложения
    print(_, key, value)
    chat_id = call.message.chat.id # получения id чата где была нажата кнопка
    msg_id = call.message.message_id # получения id сообщения где была нажата кнопка
    bot.edit_message_text(chat_id=chat_id, message_id=msg_id, text='Открываем') # Изменяем сообщения когда была нажата соотвествующая кнопка
    open_app(call.message, key, value) # указываем имя функции которая автоматический запуститься при нажатия кнопки и передаем соотвествующие аргументы

def open_app(message: Message, key, value): # Создаем функцию и передаем объект message с аннотацией типа Message с аргументами <key, value>
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    try: # блок кода, в котором выполняются операции, способные вызвать ошибку
        if key == 'TGM': # если переменная key будет равняться слову то запускаем код ниже
            open_telegram() # из файла <func_app_users> запускаем функцию <open_telegram>
            bot.send_message(chat_id, f'Открыто приложение {value} ✅') # отправляем соотвествующий текст пользователю с указанием приложения
        elif key == 'GLE': # иначе если переменная key будет равняться слову то запускаем код ниже
            open_google() # из файла <func_app_users> запускаем функцию <open_google>
            bot.send_message(chat_id, f'Открыто приложение {value} ✅') # отправляем соотвествующий текст пользователю с указанием приложения
        elif key == 'STM':  # иначе если переменная key будет равняться слову то запускаем код ниже
            open_steam() # из файла <func_app_users> запускаем функцию <open_steam>
            bot.send_message(chat_id, f'Открыто приложение {value} ✅') # отправляем соотвествующий текст пользователю с указанием приложения
        elif key == 'PRK':  # иначе если переменная key будет равняться слову то запускаем код ниже
            open_conductor() # из файла <func_app_users> запускаем функцию <open_conductor>
            bot.send_message(chat_id, f'Открыто приложение {value} ✅') # отправляем соотвествующий текст пользователю с указанием приложения
        elif key == 'PYM':  # иначе если переменная key будет равняться слову то запускаем код ниже
            open_PyCharm() # из файла <func_app_users> запускаем функцию <open_PyCharm>
            bot.send_message(chat_id, f'Открыто приложение {value} ✅') # отправляем соотвествующий текст пользователю с указанием приложения
        elif key == 'ZON':  # иначе если переменная key будет равняться слову то запускаем код ниже
            open_zona() # из файла <func_app_users> запускаем функцию <open_zona>
            bot.send_message(chat_id, f'Открыто приложение {value} ✅') # отправляем соотвествующий текст пользователю с указанием приложения
        elif key == 'YMU':  # иначе если переменная key будет равняться слову то запускаем код ниже
            open_yandex_music() # из файла <func_app_users> запускаем функцию <open_yandex_music>
            bot.send_message(chat_id, f'Открыто приложение {value} ✅') # отправляем соотвествующий текст пользователю с указанием приложения
    except: # перехватывает возникшие исключения при ошибке
        bot.send_message(chat_id, f'''
        Возникла ошибка при открытии {value} воспользуйтесь командой /help и обратитесь к разработчику''') # отправляем соотвествующий текст пользователю при возникновении ошибки


# ================== Выключить ПК 🛑 ==========================
@bot.message_handler(regexp='Выключить ПК 🛑') # Создаем декаратор и указываем на что он будет реагировать на кнопку <Выключить ПК 🛑>
def off_btn_comp(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Выключаем ПК 👋') # отправляем соотвествующий текст пользователю
    turn_off_comp(message) # указываем имя функции которая автоматический запуститься при нажатия кнопки и передаем объект message

def turn_off_comp(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    try: # блок кода, в котором выполняются операции, способные вызвать ошибку
        off_comp() # из файла <func_settings> запускаем функцию <off_comp>
    except: # перехватывает возникшие исключения при ошибке
        bot.send_message(chat_id, 'При выключении возникла ошибка ❌') # отправляем соотвествующий текст пользователю при возникновении ошибки

# ================== Перезагрузить ПК 🔁 ==========================
@bot.message_handler(regexp='Перезагрузить ПК 🔁') # Создаем декаратор и указываем на что он будет реагировать на кнопку <Перезагрузить ПК 🔁>
def rebot_btn_comp(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Перезагружаем ПК ⏳') # отправляем соотвествующий текст пользователю
    turn_rebot_comp(message) # указываем имя функции которая автоматический запуститься при нажатия кнопки и передаем объект message

def turn_rebot_comp(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    try: # блок кода, в котором выполняются операции, способные вызвать ошибку
        reboot_comp() # из файла <func_settings> запускаем функцию <reboot_comp>
    except: # перехватывает возникшие исключения при ошибке
        bot.send_message(chat_id, 'При перезагрузки возникла ошибка ❌') # отправляем соотвествующий текст пользователю при возникновении ошибки

# ================== Выключить ПК через время ⏳ ==========================
@bot.message_handler(regexp='Выключить ПК через время ⏳') # Создаем декаратор и указываем на что он будет реагировать на кнопку <Выключить ПК через время ⏳>
def turn_off_time(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Введите время(в секундах) когда хотите выключить ПК: ') # отправляем соотвествующий текст пользователю
    bot.register_next_step_handler(message, off_time_comp) # регистрируем следующий шаг для взаимосвязи и передаем объект message с названием следующей функции

def off_time_comp(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    seconds = message.text # создаем переменную <seconds> и присваиваем ей значение которое ввел пользователь
    try: # блок кода, в котором выполняются операции, способные вызвать ошибку
        seconds_int = int(seconds) # создаем переменную <seconds_int> и присваиваем ей значение целого числа <int(seconds)>
        turn_off_after_a_while(seconds_int) # из файла <func_settings> запускаем функцию <turn_off_after_a_while> c передачей аргумента числового значения <seconds_int>
        bot.send_message(chat_id, f'ПК будет отключен через {seconds_int} cек. ⏳') # отправляем соотвествующий текст пользователю с указываем секунд
    except ValueError: # перехватывает возникшие исключения при ошибке
        bot.send_message(chat_id, 'Пожалуйста, введите время цифрами (в секундах). ❌') # отправляем соотвествующий текст пользователю при возникновении ошибки если введено буквами значение
    except: # перехватывает возникшие исключения при ошибке
        bot.send_message(chat_id, f'При выключение ПК через некоторое время(в секундах)-{seconds} возникла ошибка ❌') # отправляем соотвествующий текст пользователю при возникновении ошибки

# ================== Отменить выключение ПК через время ⛔ ==========================
@bot.message_handler(regexp='Отменить выключение ПК через время ⛔️') # Создаем декаратор и указываем на что он будет реагировать на кнопку <Отменить выключение ПК через время ⛔>
def cancel_off(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Отменить выключение ПК') # отправляем соотвествующий текст пользователю
    off_cancel_mode_comp(message) # указываем имя функции которая автоматический запуститься при нажатия кнопки и передаем объект message

def off_cancel_mode_comp(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    try: # блок кода, в котором выполняются операции, способные вызвать ошибку
        cancel_off_comp() # из файла <func_settings> запускаем функцию <cancel_off_comp>
        bot.send_message(chat_id, 'ПК не будет выключен через некоторое время ✅') # отправляем соотвествующий текст пользователю
    except: # перехватывает возникшие исключения при ошибке
        bot.send_message(chat_id, 'При отмене выключения ПК через определённое время, возникла ошибка ❌') # отправляем соотвествующий текст пользователю при возникновении ошибки

# ================== Спящий режим 💤 ==========================
@bot.message_handler(regexp='Спящий режим 💤') # Создаем декаратор и указываем на что он будет реагировать на кнопку <Спящий режим 💤>
def sleep_mode(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Переводим в спящий режим ПК 😴') # отправляем соотвествующий текст пользователю
    sleep_mode_comp(message) # указываем имя функции которая автоматический запуститься при нажатия кнопки и передаем объект message

def sleep_mode_comp(message: Message): # Создаем функцию и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    try: # блок кода, в котором выполняются операции, способные вызвать ошибку
        sleep_comp() # из файла <func_settings> запускаем функцию <sleep_comp>
    except: # перехватывает возникшие исключения при ошибке
        bot.send_message(chat_id, 'При переводе в спящий режим возникла ошибка ❌') # отправляем соотвествующий текст пользователю при возникновении ошибки


# ================== Получения отзыва ==========================
@bot.message_handler(regexp='Получить отзывы о ТГ боте ⭐') # Создаем декаратор и указываем на что он будет реагировать на кнопку <Получить отзывы о ТГ боте ⭐>
def get_users_info(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    try: # блок кода, в котором выполняются операции, способные вызвать ошибку
        grade = get_grade_info_db() # в переменную grade присваиваем из файла <db_grade> функцию <get_grade_info_db>
        if grade: # если данные найдены то выполняется код ниже
            result = '📋 Список отзывов:' # в переменную <result> присваиваем соотвествующий текст
            for value in grade: # запускем цикл из переменной <grade>
                result += f'''\n\nID {value[0]}\nКомментарий: {value[1]}\nДата и время: {value[2]}''' # в переменную <result> добавляем и склеиваем данные получение из цикла по соотвествующем индексам
        else: # если данные не найдены выполнится код ниже
            result = 'Отзывы не найдены ❌' # в переменную <result> добавляем и склеиваем соотвествующий текст
    except: # перехватывает возникшие исключения при ошибке
        result = 'Данные не найдены в БЗ.' # в переменную <result> добавляем и склеиваем соотвествующий текст
    bot.send_message(chat_id, result, reply_markup=menu_btn()) # отправляем текст которые был получен в переменную <result> пользователю c кнопками из файла <buttons> c функцией <menu_btn>


# Это обратчик удаление данных из БЗ по кнопки из функции <delete_history_info>
# проверям нажати ли кнопка и запускам свзязную с ней функциию.
@bot.callback_query_handler(lambda call: call.data == 'clear_all_history')
def handle_clear_history(call: CallbackQuery): # создаение функции и передача сигналов о нажатии кнопки
    chat_id = call.message.chat.id # получения id чата где была нажата кнопка
    msg_id = call.message.message_id # получения id сообщения где была нажата кнопка
    try: # блок кода, в котором выполняются операции, способные вызвать ошибку
        delete_history_info(chat_id) # вызов функции с передачей аргумента id чата
        bot.answer_callback_query(call.id, text='История очищена!') # уведолмение в ТГ по тексту
        bot.edit_message_text(chat_id=chat_id, message_id=msg_id, text='Вся история запросов успешно удалена ✅') # Изменение сообщения когда была нажата кнопка
    except: # перехватывает возникшие исключения при ошибке
        bot.answer_callback_query(call.id, text='Ошибка при удалении из БД ❌', show_alert=True) # уведолмение в ТГ по тексту


# ================== Оценка ==========================
@bot.message_handler(commands=['grade']) # Создаем декаратор и указываем на что он будет реагировать на команду </grade>
def command_grade(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    bot.send_message(chat_id, 'Отправьте боту свой юзернейм (например, @username):', reply_markup=ReplyKeyboardRemove()) # отправляем соотвествующий текст пользователю с закрытием клавиатуры
    bot.register_next_step_handler(message, get_username) # регистрируем следующий шаг для взаимосвязи и передаем объект message с названием следующей функции

def get_username(message: Message): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    username = message.text # создаем переменную username и присваиваем ей текст который отправил пользователь
    bot.send_message(chat_id, 'Теперь напишите ваше предложение по улучшению ТГ бота:') # отправляем текст пользователю
    bot.register_next_step_handler(message, get_grade, username) # регистрируем следующий шаг для взаимосвязи и передаем объект message с названием следующей функции и полученной информацией username

def get_grade(message: Message, username): # Создаем функции и передаем объект message с аннотацией типа Message
    chat_id = message.chat.id # создаем переменную chat_id и присваиваем id чата пользователя
    grade = message.text # создаем переменную grade и присваиваем ей текст который отправил пользователь
    try: # блок кода, в котором выполняются операции, способные вызвать ошибку
        save_grade_info(chat_id, username, grade) # вызываем функцию <save_grade_info> из файла <db_grade> и передаем соотвествующие аргументы.
        result = 'Спасибо! Ваше предложение успешно сохранено.' # в переменную <result> присваиваем соотвествующий текст
    except: # перехватывает возникшие исключения при ошибке
        result = 'Произошла ошибка при сохранении данных.' # в переменную <result> присваиваем соотвествующий текст

    bot.send_message(chat_id, result, reply_markup=ReplyKeyboardRemove()) # отправляем текст которые был получен в переменную <result> пользователю


bot.infinity_polling() # запуск бота в бесконечном цикле, перехватывает сетевые ошибки, делает паузу и продолжает работу без падения скрипта.
