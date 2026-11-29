# Файл содержит функции для запуска установленных приложений на Windows-компьютере.
# Использует системные пути к исполняемым файлам и модуль subprocess для запуска
# Telegram, Google Chrome, Steam, Проводника, PyCharm, Zona и Яндекс Музыки.

import os
import subprocess

# ================= функции открытия приложений =======================
def open_telegram():
    path = os.path.expandvars(r'C:\Users\user\AppData\Roaming\Telegram Desktop\Telegram.exe')
    subprocess.Popen([path])

def open_google():
    path = os.path.expandvars(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
    subprocess.Popen([path])

def open_steam():
    path = os.path.expandvars(r'E:\steam\steam.exe')
    subprocess.Popen([path])

def open_conductor():
    path = os.path.expandvars(r'C:\Windows\explorer.exe')
    subprocess.Popen([path])

def open_PyCharm():
    path = os.path.expandvars(r'C:\Program Files\JetBrains\PyCharm 2025.2.4\bin\pycharm64.exe')
    subprocess.Popen([path])

def open_zona():
    path = os.path.expandvars(r'C:\Program Files\Zona\Zona.exe')
    subprocess.Popen([path])

def open_yandex_music():
    path = os.path.expandvars(r'C:\Users\user\AppData\Local\Programs\YandexMusic\Яндекс Музыка.exe')
    subprocess.Popen([path])
