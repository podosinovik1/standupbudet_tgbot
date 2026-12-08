import logging
import sys

import module


def logging_setup(root_log_name='app', error_log_file_name=None):
    """Функция для конфигурации логгера"""
    # Общая конфигурация логгера
    # TODO
    ## Устанавливаем имя root-логгера
    log = logging.getLogger(root_log_name)
    ## Уровень DEBUG по умолчанию
    log.setLevel(logging.DEBUG)
    ## Настройка хендлера - вывод в консоль
    sh = logging.StreamHandler(sys.stdout)
    ## Формат Время - Логгер - Уровень - Сообщение
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    sh.setFormatter(formatter)
    log.handlers.clear()
    ## Устанавливаем стрим-хендлер
    log.addHandler(sh)

    if error_log_file_name:
        ## Записываем сообщения с уровнем ERROR, CRITICAL
        errh = logging.FileHandler(error_log_file_name)
        errh.setLevel(logging.ERROR)
        errh.setFormatter(formatter)
        log.addHandler(errh)

    return log

log = logging_setup(root_log_name='app', error_log_file_name='error.log')

try:
    log.debug('Calling module function.')
    module.counter()
except KeyboardInterrupt as k:
    log.warning('KeyboardInterrupt')