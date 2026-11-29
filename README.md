 <p align="center">
  <img src="https://github.com/user-attachments/assets/fd1635b4-6298-4835-a8e0-49b263694887" alt="Telegram AI Assistant" width="850">
</p>

<p align="center">
  <b>Умный Telegram-бот с искусственным интеллектом и возможностью удалённого управления Windows-компьютером.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Telegram-Bot-26A5E4?style=for-the-badge&logo=telegram&logoColor=white">
  <img src="https://img.shields.io/badge/Groq-API-F55036?style=for-the-badge&logo=groq&logoColor=white">
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Status-Development-orange?style=flat-square">
  <img src="https://img.shields.io/github/repo-size/Ilya7443/My-Project-qroq?style=flat-square&label=Repository%20size">
  <img src="https://img.shields.io/github/last-commit/Ilya7443/My-Project-qroq?style=flat-square&label=Last%20commit">
  <img src="https://img.shields.io/github/stars/Ilya7443/My-Project-qroq?style=flat-square&label=Stars">
  <img src="https://img.shields.io/github/forks/Ilya7443/My-Project-qroq?style=flat-square&label=Forks">
</p>

---

# 🤖 Telegram AI Assistant — Groq API

Telegram-бот на Python, объединяющий возможности искусственного интеллекта и управление Windows-компьютером через Telegram.

## ✨ Возможности

- 🤖 **Искусственный интеллект** — общение с ИИ через Groq API.
- 👤 **Регистрация и авторизация** — создание учётной записи и вход в систему.
- 💬 **История запросов** — сохранение запросов пользователя и ответов ИИ.
- ⭐ **Отзывы** — возможность оставлять оценки и отзывы.
- 🖥️ **Запуск приложений Windows** — управление запуском установленных программ через Telegram.
- ⚙️ **Управление компьютером** — выключение, перезагрузка, переход в спящий режим, отложенное выключение и его отмена.

## 🛠️ Технологии

| Технология | Назначение |
|---|---|
| Python | Основной язык программирования |
| pyTelegramBotAPI | Создание и управление Telegram-ботом |
| Groq API | Взаимодействие с искусственным интеллектом |
| SQLite3 | Работа с базой данных |
| python-dotenv | Загрузка переменных окружения |
| subprocess | Запуск приложений Windows |
| os | Выполнение системных команд Windows |

**Модель ИИ:** `openai/gpt-oss-120b`

## 📦 Дополнительные файлы

| Файл | Описание |
|---|---|
| `requirements.txt` | Содержит список необходимых Python-библиотек и их версий для установки зависимостей проекта. |
| `.env.example` | Шаблон файла с переменными окружения, содержащий названия необходимых ключей для работы бота. |

### 📄 requirements.txt

В файле указаны используемые библиотеки и их версии:

```text
pyTelegramBotAPI==4.37.1
python-dotenv==1.2.4
groq==1.7.0
```

Для установки всех зависимостей используется команда:

```bash
pip install -r requirements.txt
```

### ⚙️ .env.example

Файл содержит шаблон переменных окружения:

```env
TOKEN_BOT=
GROQ_API_KEY=
```

На его основе необходимо создать файл `.env` и указать собственные ключи:

- `TOKEN_BOT` — токен Telegram-бота, полученный у [@BotFather](https://t.me/BotFather).
- `GROQ_API_KEY` — API-ключ Groq, который можно получить в [Groq Console](https://console.groq.com/keys).

## 🚀 Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/Ilya7443/My-Project-qroq.git
```

Перейдите в папку проекта:

```bash
cd My-Project-qroq
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
```

Активация виртуального окружения в Windows:

```bash
venv\Scripts\activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения

Создайте файл `.env` на основе `.env.example` и добавьте необходимые ключи:

```env
TOKEN_BOT=your_telegram_bot_token
GROQ_API_KEY=your_groq_api_key
```

### 5. Запуск бота

```bash
python run.py
```

После запуска бот начнёт принимать сообщения в Telegram.

## 🗄️ База данных

Для хранения информации используется SQLite3.

При запуске `run.py` необходимые таблицы создаются автоматически. Для этого вызываются функции создания таблиц с использованием `CREATE TABLE IF NOT EXISTS`.

В базе данных используются три таблицы:

| Таблица | Назначение |
|---|---|
| `users` | Хранение данных пользователей для регистрации и авторизации |
| `grade` | Хранение отзывов и оценок |
| `history` | Хранение запросов пользователей и ответов искусственного интеллекта |

### Основные возможности работы с базой данных

- Регистрация новых пользователей.
- Проверка данных при авторизации.
- Проверка уникальности имени пользователя.
- Сохранение отзывов и оценок.
- Сохранение запросов и ответов ИИ.
- Получение последних 10 записей истории пользователя.
- Удаление истории запросов пользователя.

## 👨‍💻 Автор проекта

<p align="center">
  <a href="https://github.com/Ilya7443">
    <img src="https://img.shields.io/badge/GitHub-Ilya7443-181717?style=for-the-badge&logo=github&logoColor=white">
  </a>
</p>

<p align="center">
  <a href="https://github.com/Ilya7443/My-Project-qroq">📂 Исходный код проекта</a>
</p>

---

<p align="center">
  ⭐ Если проект оказался интересным, поставьте звезду репозиторию!
</p>

<p align="center">
  <i>Создано с ❤️ на Python</i>
</p>
