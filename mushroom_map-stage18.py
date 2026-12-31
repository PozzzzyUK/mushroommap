# === Stage 18: История изменений ===
# Project: MushroomMap
from datetime import date


class MushroomSpot:
    def __init__(self, name, forest, season, found_date):
        self.name = name
        self.forest = forest
        self.season = season
        self.found_date = found_date
        self.changes = []

    def record_change(self, field, old_value, new_value, date):
        self.changes.append(
            {"field": field, "old_value": old_value,
             "new_value": new_value, "date": date}
        )

    def get_change_history(self):
        return self.changes


def print_history(spot):
    if not spot.changes:
        print("История изменений пуста.")
        return
    print(f"История изменений для {spot.name}:")
    for change in spot.changes:
        print(f"  {change['date']}: {change['field']} "
              f"изменено с {change['old_value']} на {change['new_value']}")
