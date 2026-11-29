# Файл отвечает за работу с регистрацией и авторизацией пользователей через базу данных SQLite (data_users.db).
# Содержит функции для создания таблицы пользователей, проверки учётных данных
# при входе и регистрации новых пользователей с проверкой уникальности имени.

import sqlite3

# Создаёт таблицу users для хранения данных зарегистрированных пользователей.
def create_table_users():
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    cursor.execute('''
     CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chat_id TEXT UNIQUE,
        username TEXT UNIQUE,
        password TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    db.commit()
    db.close()


# Проверяет логин и пароль пользователя при авторизации.
def authorization_users(username, password):
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    cursor.execute('''SELECT * FROM users WHERE username = (?) and password = (?)
    ''', (username, password))
    result = cursor.fetchone()
    db.close()
    return result


# Регистрирует нового пользователя, проверяет занятость имени и сохраняет его данные.
def register_users(chat_id, username, password):
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    # Ищем, есть ли такой ник в таблице users
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    # Если запись НАЙДЕНА (не None), значит ник занят -> возвращаем False
    existing_user = cursor.fetchone()
    if existing_user is not None:
        db.close()
        return False
    # Если запись НЕ НАЙДЕНА -> сохраняем нового пользователя и возвращаем True
    cursor.execute('''INSERT INTO users(chat_id, username, password) VALUES (?, ?, ?)
    ''', (chat_id, username, password))
    db.commit()
    db.close()
    return True


