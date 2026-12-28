# === Stage 17: Смена статуса ===
# Project: MushroomMap
status_transitions = {
    "active": {"closed", "archived", "suspended"},
    "closed": {"reopened", "archived"},
    "archived": {"reopened"},
    "suspended": {"reopened", "closed"},
}

REASONS = {
    "closed": "Участок временно закрыт для сбора",
    "archived": "Участок выведен из активного использования",
    "suspended": "Участок приостановлен из-за нарушений",
    "reopened": "Участок снова доступен для сбора",
}


def change_status(place, new_status, reason, note=""):
    if new_status not in status_transitions:
        raise ValueError(f"Недопустимый статус: {new_status}")
    if place["status"] not in status_transitions[place["status"]]:
        raise ValueError(
            f"Недопустимый переход из статуса {place['status']} в {new_status}"
        )
    if reason not in REASONS:
        raise ValueError(f"Недопустимая причина: {reason}")
    place["status"] = new_status
    place["reason"] = REASONS[reason]
    place["note"] = note
    place["status_changed"] = True
    return place
