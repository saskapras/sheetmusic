# === Stage 8: Генерация идентификаторов ===
# Project: SheetMusic
import uuid
from typing import Optional


PROJECT_PREFIX = "sm"


def generate_unique_id() -> str:
    return f"{PROJECT_PREFIX}-{uuid.uuid4().hex}"


def is_id_in_use(id_to_check: str, used_ids: set) -> bool:
    return id_to_check in used_ids


def generate_unique_id_with_check(
    used_ids: set,
    max_attempts: int = 1000,
) -> str:
    for _ in range(max_attempts):
        candidate_id = generate_unique_id()
        if not is_id_in_use(candidate_id, used_ids):
            used_ids.add(candidate_id)
            return candidate_id
    raise RuntimeError("Не удалось сгенерировать уникальный идентификатор")


class IdRegistry:
    def __init__(self) -> None:
        self._used_ids: set = set()

    def register(self, id_to_check: str) -> str:
        if is_id_in_use(id_to_check, self._used_ids):
            raise ValueError(f"Идентификатор {id_to_check} уже используется")
        self._used_ids.add(id_to_check)
        return id_to_check

    def is_available(self, id_to_check: str) -> bool:
        return not is_id_in_use(id_to_check, self._used_ids)

    def get_used_ids(self) -> set:
        return set(self._used_ids)


def get_unused_id(used_ids: set, prefix: str = PROJECT_PREFIX) -> str:
    while True:
        candidate_id = f"{prefix}-{uuid.uuid4().hex}"
        if not is_id_in_use(candidate_id, used_ids):
            return candidate_id


def is_valid_key_id(key_id: Optional[str]) -> bool:
    if not key_id or not isinstance(key_id, str):
        return False
    parts = key_id.split("-")
    return len(parts) == 2 and parts[0] == PROJECT_PREFIX
