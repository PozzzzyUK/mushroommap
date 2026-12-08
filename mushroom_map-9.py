# === Stage 9: Текстовый поиск ===
# Project: MushroomMap
import re


def highlight_matches(text, query):
    text = str(text)
    query = str(query).strip()
    if not query:
        return text
    pattern = re.compile(re.escape(query), re.IGNORECASE)

    def _replace(match):
        return '\033[31m' + match.group(0) + '\033[0m'

    return pattern.sub(_replace, text)


def search_places_by_text(places, query):
    lower = str(query).strip().lower()
    if not lower:
        return list(places)

    result = []
    for place in places:
        fields = [
            str(place.get('name', '')).lower(),
            str(place.get('forest', '')).lower(),
            str(place.get('season', '')).lower(),
            str(place.get('date', '')).lower(),
        ]
        if any(lower in field for field in fields):
            result.append(place)
    return result


if __name__ == '__main__':
    sample_places = [
        {'name': 'Большой Пихтовый', 'forest': 'Пихтовый лес', 'season': 'Осень', 'date': '2024-09-15'},
        {'name': 'Солнечная поляна', 'forest': 'Сосновый бор', 'season': 'Лето', 'date': '2024-08-03'},
        {'name': 'Тёмный овраг', 'forest': 'Мшистый лес', 'season': 'Осень', 'date': '2024-10-01'},
    ]

    for term in ['пихт', 'осень', 'bor', '']:
        print(f'Поиск: "{term}"')
        matches = search_places_by_text(sample_places, term)
        for place in matches:
            print('  ', highlight_matches(place['name'], term),
                  highlight_matches(place['forest'], term),
                  highlight_matches(place['season'], term),
                  highlight_matches(place['date'], term))
        print()
