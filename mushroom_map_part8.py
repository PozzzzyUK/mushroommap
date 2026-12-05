# === Stage 8: Сортировка записей ===
# Project: MushroomMap
import datetime


def sort_places_by_name(places, reverse=False):
    return sorted(places, key=lambda place: place.name, reverse=reverse)


def sort_places_by_date(places, reverse=False):
    return sorted(places, key=lambda place: place.created_at, reverse=reverse)


def sort_places_by_name_and_date(places, reverse=False):
    return sorted(places, key=lambda place: (place.created_at, place.name), reverse=reverse)


class Place:
    def __init__(self, name, forest, season, date_str):
        self.name = name
        self.forest = forest
        self.season = season
        self.date_str = date_str
        self.created_at = datetime.datetime.strptime(date_str, "%Y-%m-%d")

    def __repr__(self):
        return f"Place(name={self.name}, forest={self.forest}, season={self.season}, date={self.date_str})"


if __name__ == "__main__":
    sample_places = [
        Place("Дубрава", "Смоленск", "осень", "2024-10-05"),
        Place("Ольшаник", "Владимир", "лето", "2024-09-20"),
        Place("Березняк", "Смоленск", "осень", "2024-10-01"),
    ]

    print("По дате создания, по возрастанию:")
    for place in sort_places_by_date(sample_places):
        print(place)

    print("\nПо названию, по возрастанию:")
    for place in sort_places_by_name(sample_places):
        print(place)

    print("\nПо названию, по убыванию:")
    for place in sort_places_by_name(sample_places, reverse=True):
        print(place)

    print("\nПо дате, по возрастанию, затем по названию:")
    for place in sort_places_by_name_and_date(sample_places):
        print(place)
