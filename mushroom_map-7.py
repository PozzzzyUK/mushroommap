# === Stage 7: Генерация идентификаторов ===
# Project: MushroomMap
import string
import secrets


PROJECT_PREFIX = "mm"


def _is_valid_token(value: str) -> bool:
    return value and all(c in string.ascii_letters + string.digits for c in value)


def generate_id() -> str:
    while True:
        token = "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(16))
        candidate = f"{PROJECT_PREFIX}-{token}"
        if candidate not in _USED_IDS:
            _USED_IDS.add(candidate)
            return candidate


def release_id(identifier: str) -> None:
    _USED_IDS.discard(identifier)


_USED_IDS = set()
