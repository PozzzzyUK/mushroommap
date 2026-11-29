# === Stage 5: Удаление и восстановление ===
# Project: MushroomMap
import datetime


class SoftDeletedPlace:
    """Место, помеченное как удалённое, но сохраняющее данные для восстановления."""

    def __init__(self, place_id, name, forest, season, date):
        self.place_id = place_id
        self.name = name
        self.forest = forest
        self.season = season
        self.date = date
        self.deleted_at = None
        self.deleted_reason = None

    def restore(self):
        self.deleted_at = None
        self.deleted_reason = None
        return True


class PlaceStore:
    """Хранилище мест: активные, удалённые и список восстановления."""

    def __init__(self):
        self.active_places = {}
        self.deleted_places = {}
        self.restore_log = []

    def add_place(self, place_id, name, forest, season, date):
        if place_id in self.active_places:
            raise ValueError(f"Место с id {place_id} уже существует")
        place = SoftDeletedPlace(place_id, name, forest, season, date)
        self.active_places[place_id] = place
        return place

    def get_place(self, place_id):
        if place_id in self.active_places:
            return self.active_places[place_id]
        return None

    def delete_place(self, place_id, reason="user_request"):
        place = self.active_places.get(place_id)
        if place is None:
            return False
        place.deleted_at = datetime.datetime.now().isoformat()
        place.deleted_reason = reason
        del self.active_places[place_id]
        self.deleted_places[place_id] = place
        self.restore_log.append((place_id, datetime.datetime.now().isoformat()))
        return True

    def restore_place(self, place_id):
        place = self.deleted_places.get(place_id)
        if place is None:
            return False
        place.restore()
        self.active_places[place_id] = place
        del self.deleted_places[place_id]
        return True

    def list_deleted(self):
        return list(self.deleted_places.values())

    def clear_deleted(self, place_id):
        if place_id in self.deleted_places:
            del self.deleted_places[place_id]
            return True
        return False
