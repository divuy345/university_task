"""Модуль форматирования данных и строк для визуальной новеллы."""

from typing import Dict


def format_character_line(character_name: str, text: str, mood: str = "") -> str:
    """Форматирует реплику персонажа с учётом настроения (если указано).

    Args:
        character_name: Имя персонажа.
        text: Текст реплики.
        mood: Опциональное настроение или интонация.

    Returns:
        Отформатированная строка диалога.
    """
    clean_name = character_name.strip()
    clean_text = text.strip()
    if mood.strip():
        return f"{clean_name} ({mood.strip()}): {clean_text}"
    return f"{clean_name}: {clean_text}"


def format_stats_summary(stats: Dict[str, int]) -> str:
    """Формирует читаемую сводку числовых параметров игрока или сцены.

    Args:
        stats: Словарь вида «название параметра: значение».

    Returns:
        Строка со списком параметров через запятую или сообщение об их отсутствии.
    """
    if not stats:
        return "Параметры не заданы"
    parts = [f"{key}: {value}" for key, value in stats.items()]
    return ", ".join(parts)