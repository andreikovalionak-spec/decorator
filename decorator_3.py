import logging
import os
from datetime import datetime

# Создаем папку для логов, если её нет
if not os.path.exists('logs'):
    os.makedirs('logs')

# Формируем имя файла с датой, чтобы логи не перезаписывались каждый день
log_filename = f"logs/app_{datetime.now().strftime('%Y-%m-%d')}.log"

# Настраиваем логгер
logger = logging.getLogger('EnglishCard_App')
logger.setLevel(logging.DEBUG)  # Уровень DEBUG ловит всё, включая ошибки БД

# Формат сообщения: Время | Уровень | Файл:Строка | Сообщение
formatter = logging.Formatter(
    '%(asctime)s | %(levelname)-8s | %(filename)s:%(lineno)d | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# 1. Handler для файла (сохраняет историю)
file_handler = logging.FileHandler(log_filename, encoding='utf-8')
file_handler.setLevel(logging.INFO)  # В файл пишем INFO и выше
file_handler.setFormatter(formatter)

# 2. Handler для консоли (Streamlit terminal)
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.WARNING)  # В консоль показываем только WARNING/ERROR, чтобы не засорять
console_handler.setFormatter(formatter)

# Добавляем оба обработчика к логгеру
logger.addHandler(file_handler)
logger.addHandler(console_handler)

logger.info("=== Приложение запущено ===")