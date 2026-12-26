# === Stage 16: Статусы записей ===
# Project: MushroomMap
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from typing import ClassVar


class MushroomPlaceStatus(Enum):
    DISCOVERED = "discovered"
    EXPLORED = "explored"
    ACTIVE = "active"
    DORMANT = "dormant"
    ABANDONED = "abandoned"


@dataclass
class MushroomPlace:
    name: str
    forest: str
    season: str
    found_date: date
    status: MushroomPlaceStatus = MushroomPlaceStatus.DISCOVERED
    visits: list[date] = field(default_factory=list)

    ALLOWED_TRANSITIONS: ClassVar[dict[MushroomPlaceStatus, set[MushroomPlaceStatus]]] = {
        MushroomPlaceStatus.DISCOVERED: {MushroomPlaceStatus.EXPLORED, MushroomPlaceStatus.ACTIVE},
        MushroomPlaceStatus.EXPLORED: {MushroomPlaceStatus.ACTIVE, MushroomPlaceStatus.DORMANT, MushroomPlaceStatus.ABANDONED},
        MushroomPlaceStatus.ACTIVE: {MushroomPlaceStatus.DORMANT, MushroomPlaceStatus.ABANDONED},
        MushroomPlaceStatus.DORMANT: {MushroomPlaceStatus.ACTIVE, MushroomPlaceStatus.ABANDONED},
        MushroomPlaceStatus.ABANDONED: set(),
    }

    def is_allowed(self, new_status: MushroomPlaceStatus) -> bool:
        if self.status == MushroomPlaceStatus.ABANDONED:
            return False
        return new_status in self.ALLOWED_TRANSITIONS[self.status]

    def set_status(self, new_status: MushroomPlaceStatus) -> None:
        if not self.is_allowed(new_status):
            raise ValueError(
                f"Недопустимый переход: {self.status.value} -> {new_status.value}"
            )
        self.status = new_status

    def record_visit(self, visit_date: date) -> None:
        if self.status not in (
            MushroomPlaceStatus.ACTIVE,
            MushroomPlaceStatus.EXPLORED,
            MushroomPlaceStatus.DORMANT,
        ):
            return
        if visit_date not in self.visits:
            self.visits.append(visit_date)

    def possible_next_statuses(self) -> list[MushroomPlaceStatus]:
        return list(self.ALLOWED_TRANSITIONS[self.status])


@dataclass
class Finding:
    place: MushroomPlace
    species: str
    found_date: date
    count: int = 1
