# === Stage 10: Поиск по нескольким словам ===
# Project: MushroomMap
from typing import List, Dict, Set


class PlaceSearchError(Exception):
    """Ошибка поиска, если ни одно место не совпало с запросом."""


class PlaceQuery:
    """Разбор строки поиска с поддержкой множественных слов и исключений."""

    def __init__(self, query: str):
        self.raw = query.strip()
        self.positive: List[str] = []
        self.negatives: List[str] = []
        self._parse()

    def _parse(self) -> None:
        tokens = self.raw.lower().split()
        for token in tokens:
            if token.startswith("-"):
                self.negatives.append(token[1:].strip())
            else:
                self.positive.append(token)

    def matches(self, place_name: str) -> bool:
        name = place_name.lower()
        for word in self.positive:
            if word and word not in name:
                return False
        for word in self.negatives:
            if word and word in name:
                return False
        return True

    def __str__(self) -> str:
        parts = [f"и:" + " ".join(self.positive)]
        if self.negatives:
            parts.append("кроме:" + " ".join(self.negatives))
        return " ".join(p for p in parts if p)


class PlaceIndex:
    """Индекс мест для быстрого поиска по названию."""

    def __init__(self, places: List[Dict[str, str]]):
        self._places: List[Dict[str, str]] = places
        self._by_name: Set[str] = set()
        for place in self._places:
            name = place.get("название")
            if name:
                self._by_name.add(name)

    def find(self, query: str) -> List[Dict[str, str]]:
        parsed = PlaceQuery(query)
        if not parsed.positive and not parsed.negatives:
            return list(self._places)
        result: List[Dict[str, str]] = []
        for place in self._places:
            name = place.get("название", "")
            if parsed.matches(name):
                result.append(place)
        return result


if __name__ == "__main__":
    demo_places = [
        {"название": "Сосновый бор у реки", "лес": "Лес №3"},
        {"название": "Лиственный массив", "лес": "Лес №5"},
        {"название": "Горный склон", "лес": "Лес №2"},
        {"название": "Тёмный овраг", "лес": "Лес №1"},
    ]
    index = PlaceIndex(demo_places)

    print("Запрос 'сосновый река':")
    for match in index.find("сосновый река"):
        print(" -", match["название"])

    print("Запрос 'сосновый -овраг':")
    for match in index.find("сосновый -овраг"):
        print(" -", match["название"])

    print("Запрос 'лиственный -овраг':")
    for match in index.find("лиственный -овраг"):
        print(" -", match["название"])
