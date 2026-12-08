# import os
# import threading

# print(f'Процесс: {os.getpid()}')

# total_threads = threading.active_count()
# thread_name = threading.current_thread().name

# print(f'Python выполняет {total_threads} потоков')
# print(f'Имя потока: {thread_name}')

import threading

# Отдельный поток
def hello_from_thread():
    print(f'Привет от потока {threading.current_thread().name}!')
hello_thread = threading.Thread(target=hello_from_thread)
hello_thread.start()

# Главный поток
total_threads = threading.active_count()
thread_name = threading.current_thread().name

print(f'Python выполняет {total_threads} потоков')
print(f'Текущий поток {thread_name}')
hello_thread.join()