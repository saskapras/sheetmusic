# === Stage 12: Теги ===
# Project: SheetMusic
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Set

__all__ = ["Tag", "TagError", "tag", "TagRegistry", "tag_of", "tags_for"]


class TagError(Exception):
    """Ошибка, связанная с тегами ноты."""


def tag(name: str) -> str:
    """Нормализовать имя тега: привести к нижнему регистру и убрать пробелы."""
    return name.strip().lower().replace(" ", "_")


@dataclass(frozen=True)
class Tag:
    """Неизменяемый тег ноты."""

    value: str

    def __str__(self) -> str:
        return self.value


class TagRegistry:
    """Хранит множество известных тегов для ноты."""

    def __init__(self) -> None:
        self._tags: Set[str] = set()

    def add(self, name: str) -> None:
        value = tag(name)
        if not value:
            raise TagError("Тег не может быть пустым")
        self._tags.add(value)

    def remove(self, name: str) -> None:
        self._tags.discard(tag(name))

    def contains(self, name: str) -> bool:
        return tag(name) in self._tags

    def known(self) -> Iterable[str]:
        return sorted(self._tags)


def tag_of(note: "Note", name: str) -> Optional[str]:
    """Вернуть значение тега ноты по имени или None, если тег не задан."""
    return note.tags.get(tag(name))


def tags_for(note: "Note") -> List[str]:
    """Вернуть все значения тегов ноты, отсортированные по имени тега."""
    return sorted(note.tags)


@dataclass
class Note:
    """Нота с набором тегов."""

    title: str
    composer: str
    ensemble: str
    key: str
    tags: Dict[str, str] = field(default_factory=dict)

    def add_tag(self, name: str, value: str) -> None:
        self.tags[tag(name)] = tag(value)

    def remove_tag(self, name: str) -> None:
        self.tags.pop(tag(name), None)

    def search(self, name: str) -> Optional[str]:
        return self.tags.get(tag(name))
