import sqlite3
# Создание таблицы для команды grade и для добавления значений

def create_table_grade():
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    cursor.execute('''
     CREATE TABLE IF NOT EXISTS grade(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chat_id TEXT,
        username TEXT UNIQUE,
        grade TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    db.commit()
    db.close()
# create_table_grade()

def save_grade_info(chat_id, username, grade):
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    cursor.execute('''INSERT INTO grade(chat_id, username, grade) VALUES (?, ?, ?)''', (chat_id, username, grade))
    db.commit()
    db.close()


def get_grade_info_db():
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    cursor.execute('''SELECT id, grade, created_at FROM grade''')
    rows = cursor.fetchall()
    db.close()
    return rows










def create_table_history():
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    cursor.execute('''
     CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chat_id TEXT,
        text TEXT,
        result TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    db.commit()
    db.close()
create_table_history()


def save_history_info(chat_id, text, result):
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    cursor.execute('''INSERT INTO history(chat_id, text, result) VALUES (?, ?, ?)
    ''', (chat_id, text, result))
    db.commit()
    db.close()


def get_history_by_chat_id(chat_id):
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    cursor.execute('''
    SELECT * FROM history WHERE chat_id = ? LIMIT 10
    ''', (chat_id,))
    history = cursor.fetchall()
    db.close()
    return history


def delete_history_info(chat_id):
    db = sqlite3.connect('data_users.db')
    cursor = db.cursor()
    cursor.execute('''DELETE FROM history WHERE chat_id = ?
    ''', (chat_id,))
    db.commit()
    db.close()
