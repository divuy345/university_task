"""Модуль управления флагами событий и счётчиками выборов для визуальной новеллы."""

from typing import Dict


class NovelState:
    """Хранит состояние прохождения: булевы флаги событий и числовые счётчики."""

    def __init__(self) -> None:
        """Инициализирует пустые словари флагов и счётчиков."""
        self.flags: Dict[str, bool] = {}
        self.counters: Dict[str, int] = {}

    def set_flag(self, flag_name: str, value: bool = True) -> None:
        """Устанавливает значение флага события.

        Args:
            flag_name: Уникальное имя флага события.
            value: Новое булево значение флага (по умолчанию True).
        """
        self.flags[flag_name] = bool(value)

    def get_flag(self, flag_name: str, default: bool = False) -> bool:
        """Возвращает текущее значение флага или значение по умолчанию.

        Args:
            flag_name: Имя проверяемого флага.
            default: Значение, возвращаемое если флаг ещё не задан.

        Returns:
            Булево значение флага.
        """
        return self.flags.get(flag_name, default)

    def increment_counter(self, counter_name: str, step: int = 1) -> int:
        """Увеличивает счётчик выборов или параметров на заданный шаг.

        Args:
            counter_name: Имя счётчика.
            step: Величина изменения счётчика (может быть отрицательной).

        Returns:
            Обновлённое значение счётчика.
        """
        current = self.counters.get(counter_name, 0)
        updated = current + step
        self.counters[counter_name] = updated
        return updated

    def get_counter(self, counter_name: str, default: int = 0) -> int:
        """Возвращает текущее значение счётчика или значение по умолчанию.

        Args:
            counter_name: Имя счётчика.
            default: Значение по умолчанию, если счётчик отсутствует.

        Returns:
            Целочисленное значение счётчика.
        """
        return self.counters.get(counter_name, default)