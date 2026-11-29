# 🤖 Telegram AI Assistant — Groq API

<p align="center">
  <img src="https://github.com/user-attachments/assets/fd1635b4-6298-4835-a8e0-49b263694887" alt="Telegram AI Assistant" width="850">
</p>

<p align="center">
  <b>Умный Telegram-бот с искусственным интеллектом и возможностью управления Windows-компьютером.</b>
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

## 📖 О проекте

**Telegram AI Assistant** — проект на Python, объединяющий возможности искусственного интеллекта и инструменты удалённого управления Windows-компьютером через Telegram.

Для генерации ответов используется **Groq API**, для хранения пользовательских данных и истории общения — **SQLite3**, а взаимодействие с Telegram реализовано с помощью библиотеки **pyTelegramBotAPI**.

## ✨ Возможности

### 🧠 Искусственный интеллект
- Общение с ИИ через Groq API.
- Генерация ответов на русском языке.
- Помощь с программированием, текстами и повседневными вопросами.

### 👤 Управление пользователями
- Регистрация новых пользователей.
- Авторизация существующих пользователей.
- Хранение пользовательских данных в SQLite3.

### 💬 История общения
- Сохранение вопросов и ответов ИИ.
- Просмотр последних 10 запросов.
- Очистка истории сообщений.

### 🖥️ Управление Windows
- Запуск установленных приложений.
- Выключение компьютера.
- Перезагрузка системы.
- Настройка отложенного выключения.
- Отмена запланированного выключения.
- Перевод компьютера в спящий режим.

### ⭐ Обратная связь
- Возможность оценить работу бота.
- Сохранение пользовательских отзывов.

---

## 🛠️ Технологический стек

| Технология | Назначение |
|:---|:---|
| 🐍 Python | Основной язык программирования |
| 🤖 pyTelegramBotAPI | Взаимодействие с Telegram Bot API |
| 🧠 Groq API | Генерация ответов искусственного интеллекта |
| 🗄️ SQLite3 | Локальное хранение данных |
| ⚙️ python-dotenv | Работа с переменными окружения |
| 💻 OS / Subprocess | Управление Windows и запуск приложений |

---

## 📁 Структура проекта

```text
My-Project-qroq/
│
├── run.py                  # Главный файл запуска бота
├── func_ai.py              # Работа с Groq API
├── buttons.py              # Кнопки и клавиатуры Telegram
├── db_grade.py             # Оценки и история запросов
├── func_app_users.py       # Запуск приложений Windows
├── func_settings.py        # Управление питанием компьютера
├── get_db_users_data.py    # Регистрация и авторизация
│
├── tg-bot_image.jpg        # Изображение Telegram-бота
├── .env                    # Переменные окружения
├── .gitignore              # Исключения Git
└── README.md               # Документация проекта
```

---

## ⚙️ Установка и настройка

### 1. Клонирование репозитория

```bash
git clone https://github.com/Ilya7443/My-Project-qroq.git
cd My-Project-qroq
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
```

Активация виртуального окружения:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

> [!IMPORTANT]
> Функции управления питанием и запуска приложений рассчитаны на Windows. Для полноценного использования этих возможностей запускайте проект на Windows.

### 3. Установка зависимостей

```bash
pip install pyTelegramBotAPI python-dotenv groq
```

### 4. Получение API-ключей

Для работы проекта необходимы два ключа.

**Telegram Bot Token**

1. Перейдите к [@BotFather](https://t.me/BotFather).
2. Отправьте команду `/newbot`.
3. Создайте Telegram-бота.
4. Сохраните полученный токен.

**Groq API Key**

1. Откройте [Groq Console](https://console.groq.com/keys).
2. Авторизуйтесь.
3. Создайте API-ключ.
4. Сохраните его.

### 5. Настройка переменных окружения

Создайте файл `.env` в корневой папке проекта:

```env
TOKEN_BOT=ваш_telegram_bot_token
GROQ_API_KEY=ваш_groq_api_key
```

> [!WARNING]
> Не публикуйте `.env` в GitHub и не передавайте свои API-ключи третьим лицам. Убедитесь, что файл добавлен в `.gitignore`.

### 6. Настройка приложений Windows

В файле `func_app_users.py` находятся пути к приложениям, которые бот может запускать.

При необходимости измените пути в соответствии с расположением программ на вашем компьютере.

---

## 🚀 Запуск проекта

После установки зависимостей и настройки `.env` выполните:

```bash
python run.py
```

Откройте своего Telegram-бота и отправьте команду:

```text
/start
```

---

## 🗄️ База данных

Для хранения информации используется **SQLite3**.

Основные данные проекта:

| Таблица | Назначение |
|:---|:---|
| `users` | Пользовательские данные |
| `grade` | Оценки и отзывы |
| `history` | История общения с ИИ |

База данных создаётся и используется локально.

---

## 📌 Команды Telegram

| Команда | Описание |
|:---|:---|
| `/start` | Запуск бота и главное меню |
| `/help` | Информация о помощи |
| `/about` | Информация о проекте |
| `/history` | История запросов |
| `/grade` | Оценка работы бота |

---

## 🔒 Безопасность

- API-ключи хранятся в переменных окружения.
- Пользовательские данные сохраняются в SQLite3.
- SQL-запросы с пользовательскими значениями должны использовать параметризацию.
- Доступ к функциям управления компьютером необходимо ограничивать авторизацией.

> [!TIP]
> Для дальнейшего развития проекта рекомендуется добавить хеширование паролей и расширить систему проверки пользовательских разрешений.

---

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
