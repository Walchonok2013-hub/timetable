import schedule
import time
from datetime import datetime

def job():
    # Получаем текущий день месяца
    current_day = datetime.now().day
    
    # Проверяем, является ли сегодня 18-м числом
    #if current_day == 24:
    if current_day == 18:    
        # Получаем текущее время для вывода
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        message = f"Задача выполнена! Время: {current_time}"
        
        # Выводим в консоль
        print(message)
        
        # Записываем в лог‑файл
    try:
        with open('log.txt', 'a', encoding='utf-8') as log_file:
            log_file.write(f"[{current_time}] {message}\n")
        print(f"Запись добавлена в log.txt")
    except Exception as e:
        print(f"Критическая ошибка: не удалось записать в лог-файл: {e}")

# Настройка расписания: проверяем каждый день в 12:00, выполняется только 18-го числа
schedule.every().day.at("12:00").do(job)
#schedule.every(30).seconds.do(job)
print("Скрипт запущен. Ожидание выполнения задач...")
print("Для остановки нажмите Ctrl+C")

# Бесконечный цикл для проверки расписания
try:
    while True:
        schedule.run_pending()
        time.sleep(60)  # Проверяем раз в минуту
except KeyboardInterrupt:
    print("\nСкрипт остановлен пользователем.")