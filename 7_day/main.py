# @repeat_with_delay(n, delay)
import time


def repeat(n, delay):
    def repeat_with_delay(func):
        def wraping(*args, **kwargs):
            results = []
            for i in range(n):
                time.sleep(delay)
                result = func(*args, **kwargs)
                results.append(result)
            return results
        return wraping
    return repeat_with_delay

# @repeat(4, 1)
# def sing():
#     return 'Hello'


# print(sing())



# @catch_exceptions

def catch_exceptions(func):
    def wrapping(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:  # ← Ловим исключение в переменную e
            print(f"Ошибка: {e}")  # ← Используем e (сообщение ошибки)
            return None  # ← Возвращаем None
    return wrapping

@catch_exceptions
def divide(a, b):
    return a / b

# print(divide(10, 2))   # 5.0
# print(divide(10, 0))   # Ошибка: division by zero → None



import random

def retry(func):
    def wrapping(*args, **kwargs):
        for i in range(3):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                print(f"Попытка {i+1}/3: Ошибка: {e}")
                # Не возвращаем None! Продолжаем цикл
        
        # Если дошли сюда - все 3 попытки провалились
        print("Все попытки исчерпаны")
        return None
    return wrapping


# @retry
# def unstable_function():
#     if random.random() < 0.7:  # 70% шанс ошибки
#         raise Exception("Ошибка!")
#     return "Успех!"

# result = unstable_function()
# print(result)  # Может вывести "Успех!" после нескольких попыток




# @retry(max_attempts=3, delay=1, exceptions=(Exception,))

import random
import time

def retry(max_attempts=3, delay=1, exceptions=(Exception,)):
    def povtor(func):
        def wrapping(*args, **kwargs):
            print()
            for i in range(max_attempts):
                time.sleep(delay)
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"Попытка {i+1}/3: Ошибка: {e}")
            print()
        return wrapping
    return povtor


class MaxRetriesExceeded(Exception):
    '''Моя ошибка'''


@retry(max_attempts=3, delay=0.5, exceptions=(MaxRetriesExceeded))
def risky_function():
    if random.random() < 0.8:
        raise MaxRetriesExceeded("Случайная ошибка!")
    return "Готово!"

result = risky_function()
print(result)


