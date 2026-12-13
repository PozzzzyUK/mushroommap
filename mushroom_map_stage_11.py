# === Stage 11: Теги ===
# Project: MushroomMap
import re


class TagError(ValueError):
    """Ошибка валидации тега."""


def validate_tag(tag: str) -> str:
    """Проверяет и нормализует тег: без пробелов, длиной 1-30 символов."""
    if not tag:
        raise TagError("Тег не может быть пустым")
    normalized = re.sub(r"\s+", "", tag.strip()).lower()
    if not normalized:
        raise TagError("Тег не может состоять только из пробелов")
    if len(normalized) > 30:
        raise TagError("Длина тега превышает 30 символов")
    return normalized


class PlaceTagManager:
    """Управляет тегами для мест: добавление, удаление, поиск."""

    def __init__(self, place_tags: list[list[str]] | None = None):
        self._place_tags = place_tags if place_tags is not None else []

    def add_tag(self, place_index: int, tag: str) -> None:
        """Добавляет тег к месту. Повторяющиеся теги игнорируются."""
        if not (0 <= place_index < len(self._place_tags)):
            raise IndexError("Индекс места вне диапазона")
        normalized = validate_tag(tag)
        if normalized in self._place_tags[place_index]:
            return
        self._place_tags[place_index].append(normalized)

    def remove_tag(self, place_index: int, tag: str) -> bool:
        """Удаляет тег из места. Возвращает True, если тег был удалён."""
        if not (0 <= place_index < len(self._place_tags)):
            raise IndexError("Индекс места вне диапазона")
        normalized = validate_tag(tag)
        if normalized in self._place_tags[place_index]:
            self._place_tags[place_index].remove(normalized)
            return True
        return False

    def search(self, tag: str) -> list[int]:
        """Возвращает индексы мест, содержащих указанный тег (регистронезависимо)."""
        normalized = validate_tag(tag)
        return [
            index
            for index, tags in enumerate(self._place_tags)
            if normalized in tags
        ]

    def get_tags_for_place(self, place_index: int) -> list[str]:
        """Возвращает список тегов для указанного места."""
        if not (0 <= place_index < len(self._place_tags)):
            raise IndexError("Индекс места вне диапазона")
        return list(self._place_tags[place_index])

    def __len__(self) -> int:
        return len(self._place_tags)
