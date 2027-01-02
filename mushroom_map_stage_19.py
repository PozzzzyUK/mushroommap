# === Stage 19: Общая сводка ===
# Project: MushroomMap
from collections import Counter
from datetime import date


class MushroomPlaceSummary:
    """Сводка по всем «место»: общее количество,
    распределение по «лес» и самые свежие записи."""

    def __init__(self, places):
        self._places = list(places)

    @property
    def count(self):
        return len(self._places)

    @property
    def distribution_by_forest(self):
        return Counter(place["forest"] for place in self._places)

    @property
    def latest_records(self):
        return sorted(self._places,
                      key=lambda p: p["date"],
                      reverse=True)


def summarize_places(places):
    """Возвращает сводку по списку «место».

    places: список словарей с полями
    название, лес, сезон, дата (date).
    """
    return MushroomPlaceSummary(places)


if __name__ == "__main__":
    sample = [
        {"name": "Участок у ручья", "forest": "Сосновый бор",
         "season": "Осень", "date": date(2024, 9, 12)},
        {"name": "Тихая поляна", "forest": "Сосновый бор",
         "season": "Осень", "date": date(2024, 10, 3)},
        {"name": "Берёзовая роща", "forest": "Берёзовая роща",
         "season": "Лето", "date": date(2024, 8, 21)},
    ]

    summary = summarize_places(sample)
    print(f"Всего мест: {summary.count}")
    print("Распределение по лесу:")
    for forest, amount in summary.distribution_by_forest.most_common():
        print(f"  {forest}: {amount}")
    print("Самые свежие записи:")
    for place in summary.latest_records:
        print(f"  {place['name']} ({place['forest']}, "
              f"{place['season']}) — {place['date']}")
