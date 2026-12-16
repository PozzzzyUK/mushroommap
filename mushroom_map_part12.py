# === Stage 12: Группировка ===
# Project: MushroomMap
from collections import Counter


class ForestGroup:
    def __init__(self, forest, count):
        self.forest = forest
        self.count = count

    def __repr__(self):
        return f"ForestGroup(forest={self.forest!r}, count={self.count})"


def group_by_forest(places):
    counts = Counter(
        place.forest if place.forest else "без_данных" for place in places
    )
    return [ForestGroup(forest, count) for forest, count in counts.items()]


def total_places(places):
    return sum(place.count for place in places)


if __name__ == "__main__":
    sample = [
        ("Сосновый бор", "Лес А", "осень", "2024-09-01"),
        ("Горелка", "Лес А", "осень", "2024-09-05"),
        ("Тёмный лес", "Лес Б", "лето", "2024-07-20"),
        ("Полесье", "Лес Б", "осень", "2024-09-12"),
    ]

    groups = group_by_forest(sample)
    for group in groups:
        print(f"{group.forest}: {group.count} мест, "
              f"всего {total_places(groups)} находок")
