def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


# Проверка
print(calculate_average([10, 20, 30]))   # 20.0
print(calculate_average([]))            # 0


from collections.abc import Sequence
from statistics import fmean


def calculate_average(values: Sequence[float]) -> float:
    """
    Вычисляет среднее арифметическое коллекции чисел.

    Args:
        values: Коллекция чисел.

    Returns:
        Среднее значение. Возвращает 0.0, если коллекция пуста.
    """
    if not values:
        return 0.0
    return fmean(values)