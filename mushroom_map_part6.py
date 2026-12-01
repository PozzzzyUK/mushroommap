# === Stage 6: Связанная сущность ===
# Project: MushroomMap
from dataclasses import dataclass, field
from datetime import date
from typing import List, Optional


@dataclass
class MushroomFind:
    name: str
    quantity: int
    place_id: int
    location: Optional[str] = None


class MushroomMap:
    def __init__(self) -> None:
        self.finds: List[MushroomFind] = []
        self._place_counter = 1

    def add_place(self, name: str, forest: str, season: str,
                  date: Optional[date] = None) -> int:
        place_id = self._place_counter
        self._place_counter += 1
        return place_id

    def add_find(self, name: str, quantity: int, place_id: int,
                 location: Optional[str] = None) -> MushroomFind:
        mushroom = MushroomFind(name=name, quantity=quantity,
                               place_id=place_id, location=location)
        self.finds.append(mushroom)
        return mushroom
