# 🤖 Telegram AI Assistant — Groq API

Telegram-бот на Python, объединяющий возможности искусственного интеллекта и управление Windows-компьютером через Telegram.


<img width="1920" height="1080" alt="tg-bot_image" src="https://github.com/user-attachments/assets/fd1635b4-6298-4835-a8e0-49b263694887" />


![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-Bot-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-API-F55036?style=for-the-badge&logo=groq&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Status](https://img.shields.io/badge/Status-Development-orange?style=for-the-badge)

![GitHub repo size](https://img.shields.io/github/repo-size/Ilya7443/My-Project-qroq?style=flat-square)
![GitHub last commit](https://img.shields.io/github/last-commit/Ilya7443/My-Project-qroq?style=flat-square)
![GitHub stars](https://img.shields.io/github/stars/Ilya7443/My-Project-qroq?style=flat-square)
![GitHub forks](https://img.shields.io/github/forks/Ilya7443/My-Project-qroq?style=flat-square)  



Проект использует **Groq API** для генерации ответов ИИ, **SQLite3** для хранения пользовательских данных и истории запросов, а также `pyTelegramBotAPI` для взаимодействия с Telegram Bot API.

## ✨ Возможности

### 🧠 Искусственный интеллект
- Общение с ИИ через Groq API.
- Генерация ответов на русском языке.
- Помощь с программированием, текстами и повседневными вопросами.

### 👤 Пользователи
- Регистрация новых пользователей.
- Авторизация существующих пользователей.
- Хранение пользовательских данных в SQLite3.

### 💬 История запросов
- Сохранение вопросов и ответов ИИ.
- Просмотр последних 10 запросов.
- Очистка истории сообщений.

### 🖥️ Управление компьютером
- Открытие установленных приложений.
- Выключение компьютера.
- Перезагрузка компьютера.
- Выключение компьютера через заданное время.
- Отмена запланированного выключения.
- Перевод компьютера в спящий режим.

### ⭐ Обратная связь
- Возможность оставить оценку Telegram-боту.
- Сохранение отзывов в базе данных.

## 🛠️ Используемые технологии

| Технология | Назначение |
|---|---|
| Python | Основной язык программирования |
| pyTelegramBotAPI | Работа с Telegram Bot API |
| Groq API | Генерация ответов искусственного интеллекта |
| SQLite3 | Хранение данных пользователей и истории |
| python-dotenv | Загрузка переменных окружения |
| OS / Subprocess | Управление Windows и запуск приложений |

## 📁 Структура проекта

```text
My-Project-qroq/
│
├── run.py                  # Главный файл запуска Telegram-бота
├── func_ai.py              # Взаимодействие с Groq API
├── buttons.py              # Создание кнопок и клавиатур Telegram
├── db_grade.py             # Работа с оценками и историей запросов
├── func_app_users.py       # Открытие установленных приложений
├── func_settings.py        # Управление питанием компьютера
├── get_db_users_data.py    # Регистрация и авторизация пользователей
│
├── tg-bot_image.jpg        # Изображение для приветственного сообщения
├── data_users.db           # База данных SQLite3 (создаётся при работе)
├── .env                    # Переменные окружения
├── .gitignore              # Исключения Git
└── README.md               # Документация проекта
```

## ⚙️ Установка и настройка

### 1. Клонирование репозитория

```bash
git clone https://github.com/Ilya7443/My-Project-qroq.git
```

Переходим в папку проекта:

```bash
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

> [!warning]
> Функции управления питанием и открытия приложений рассчитаны на Windows. Для полноценной работы этих возможностей рекомендуется запускать проект на Windows.

### 3. Установка зависимостей

```bash
pip install pyTelegramBotAPI python-dotenv groq
```

### 4. Получение API-ключей

Для работы проекта необходимо получить два ключа.

**Telegram Bot Token**

1. Откройте [@BotFather](https://t.me/BotFather).
2. Отправьте команду `/newbot`.
3. Создайте своего Telegram-бота.
4. Сохраните полученный токен.

**Groq API Key**

1. Перейдите в [Groq Console](https://console.groq.com/keys).
2. Войдите в аккаунт.
3. Создайте новый API-ключ.
4. Сохраните его.

### 5. Настройка переменных окружения

В корневой папке проекта создайте файл `.env`:

```env
TOKEN_BOT=ваш_токен_telegram_бота
GROQ_API_KEY=ваш_ключ_groq_api
```

> [!warning]
> Не публикуйте файл `.env` и не передавайте API-ключи третьим лицам. Убедитесь, что `.env` добавлен в `.gitignore`.

### 6. Настройка приложений Windows

В файле `func_app_users.py` указаны пути к приложениям, которые бот может запускать.

Если приложения установлены в других директориях, необходимо изменить соответствующие пути в функциях открытия программ.

## 🚀 Запуск проекта

После выполнения всех шагов запустите главную программу:

```bash
python run.py
```

Откройте своего Telegram-бота и отправьте команду:

```text
/start
```

## 🗄️ База данных

Проект использует SQLite3 для локального хранения информации.

Основные таблицы:

| Таблица | Назначение |
|---|---|
| `users` | Данные зарегистрированных пользователей |
| `grade` | Оценки и отзывы пользователей |
| `history` | История запросов и ответов ИИ |

База данных `data_users.db` используется для хранения этих данных.

## 📌 Команды Telegram-бота

| Команда | Описание |
|---|---|
| `/start` | Запуск бота и отображение главного меню |
| `/help` | Информация о технической поддержке |
| `/about` | Информация о возможностях бота |
| `/history` | Просмотр истории запросов |
| `/grade` | Оценка Telegram-бота |

## 🔒 Безопасность

- API-ключи хранятся в переменных окружения.
- Данные пользователей сохраняются в локальной базе SQLite3.
- Для SQL-запросов с пользовательскими значениями используются параметры.

**Важно:** перед использованием проекта в публичной среде рекомендуется дополнительно реализовать хеширование паролей пользователей и проверить ограничения доступа к функциям управления компьютером.

## 👨‍💻 Автор

**Ilya7443**

- GitHub: [@Ilya7443](https://github.com/Ilya7443)
- Repository: [My-Project-qroq](https://github.com/Ilya7443/My-Project-qroq)

---

*Проект создан в учебных целях для изучения Python, Telegram Bot API, работы с внешними API и базами данных SQLite3.*
