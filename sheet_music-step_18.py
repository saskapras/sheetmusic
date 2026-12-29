# === Stage 18: Избранное ===
# Project: SheetMusic
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Set


__all__ = ["is_favorited", "toggle_favorite", "get_favorites", "is_favorite"]


@dataclass(frozen=True)
class Favorite:
    note_id: str
    added_at: float = field(default_factory=time.time)


def is_favorited(note: dict, favorites: Set[str]) -> bool:
    return note.get("id") in favorites


def toggle_favorite(note: dict, favorites: Set[str]) -> bool:
    note_id = note.get("id")
    if note_id in favorites:
        favorites.discard(note_id)
        return False
    favorites.add(note_id)
    return True


def get_favorites(favorites: Set[str]) -> List[str]:
    return sorted(favorites)


def favorite_count(favorites: Set[str]) -> int:
    return len(favorites)
