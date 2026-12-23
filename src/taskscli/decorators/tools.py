"""Декораторы log_calls, count_calls и retry (Задание 2 ЛР 8)."""

import functools
from typing import Any, Callable


def log_calls(func: Callable) -> Callable:
    """Декоратор: выводит имя, аргументы и результат каждого вызова."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"[LOG] Вызов '{func.__name__}' с аргументами {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f'[LOG] Результат: {result}')
        return result
    return wrapper


def count_calls(func: Callable) -> Callable:
    """Декоратор: считает вызовы, счётчик доступен как func.call_count."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0  # инициализация вне wrapper, иначе сбрасывался бы
    return wrapper


def retry(times: int = 3) -> Callable:
    """Декоратор с параметром: повторяет вызов до times раз при исключении."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    last_exception = error
                    print(f'[RETRY] Попытка {attempt}/{times} не удалась: {error}')
            raise last_exception  # все попытки провалились
        return wrapper
    return decorator
