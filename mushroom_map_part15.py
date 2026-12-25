# === Stage 15: Поиск дубликатов ===
# Project: MushroomMap
from datetime import date

def normalize_place(place):
    if not isinstance(place, dict):
        raise TypeError("место должно быть словарём")

    name = (place.get("название") or "").strip()
    forest = (place.get("лес") or "").strip()
    season = (place.get("сезон") or "").strip()
    day = place.get("дата")

    if isinstance(day, str):
        day = day.strip()
        for fmt in ("%d.%m.%Y", "%Y-%m-%d", "%d %B %Y", "%d.%m.%Y"):
            try:            # noqa: F821
                day = date.fromisoformat(day)
                break
            except ValueError:
                continue
        else:
            try:
                day = date(*map(int, day.split(".")))
            except (ValueError, TypeError):
                day = None
    elif not isinstance(day, date):
        day = None

    return {
        "название": name.lower(),
        "лес": forest.lower(),
        "сезон": season.lower(),
        "дата": day,
    }


def place_key(place):
    return (
        normalize_place(place)["название"],
        normalize_place(place)["лес"],
        normalize_place(place)["сезон"],
        normalize_place(place)["дата"],
    )


def find_duplicate_places(places):
    seen = {}
    duplicates = []

    for place in places:
        key = place_key(place)
        if key in seen:
            duplicates.append((seen[key], place))
        else:
            seen[key] = place

    return duplicates


if __name__ == "__main__":
    sample = [
        {"название": "Сосновый бор", "лес": "Лес №1", "сезон": "осень", "дата": "15.09.2023"},
        {"название": "сОСНОВЫЙ БОР", "лес": "лес №1", "сезон": "ОСЕНЬ", "дата": "2023-09-15"},
        {"название": "Сосновый бор", "лес": "Лес №2", "сезон": "осень", "дата": "15.09.2023"},
        {"название": "Берёзовая роща", "лес": "Лес №1", "сезон": "лето", "дата": "01.07.2023"},
    ]

    for first, second in find_duplicate_places(sample):
        print("Дубликаты:", first["название"], "—", second["название"])
