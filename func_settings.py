import os

# ================ Функция Выключение ПК ===============
def off_comp():
    os.system('shutdown /s /t 1')

# =============== Функция Перезагрузки ПК ==============
def reboot_comp():
    os.system('shutdown /r /t 1')

# =============== Функция Спящего режима ПК ==============
def sleep_comp():
    os.system('rundll32.exe powrprof.dll,SetSuspendState 0,1,0')

# =============== Функция отключения ПК по времени ==============
def turn_off_after_a_while(seconds):
    os.system(f'shutdown /s /t {seconds}')

# =============== Функция Отмена спящего режима ПК ==============
def cancel_off_comp():
  os.system('shutdown /a')
