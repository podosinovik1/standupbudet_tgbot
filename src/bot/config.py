import os
from dotenv import load_dotenv

load_dotenv()

DEBUG = True

# Конфигурация бота
TOKEN = os.environ.get('TOKEN')

# Конфигурация соединения с сервером Standup Budet
BASE_URL = 'https://localhost/api/' if DEBUG else 'https://standupbudet.ru/api/'

SSL_VERIFY_IGNORE = ['https://localhost/api/', ]