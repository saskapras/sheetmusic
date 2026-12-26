# === Stage 17: Массовое обновление ===
# Project: SheetMusic
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable, Optional


@dataclass
class Note:
    title: str
    composer: str = ""
    ensemble: str = ""
    key: str = ""
    tags: set = field(default_factory=set)


FilterPredicate = Callable[[Note], bool]


def _clone(note: Note) -> Note:
    return Note(
        title=note.title,
        composer=note.composer,
        ensemble=note.ensemble,
        key=note.key,
        tags=set(note.tags),
    )


def select_notes(
    notes: Iterable[Note],
    predicate: FilterPredicate,
) -> list[Note]:
    return [note for note in notes if predicate(note)]


def preview_changes(
    notes: Iterable[Note],
    predicate: FilterPredicate,
    mutator: Callable[[Note], None],
) -> list[dict]:
    targets = select_notes(notes, predicate)
    changes: list[dict] = []
    for note in targets:
        clone = _clone(note)
        mutator(clone)
        changed = clone != note
        if not changed:
            continue
        changes.append(
            {
                "title": clone.title,
                "composer": clone.composer,
                "ensemble": clone.ensemble,
                "key": clone.key,
            }
        )
    return changes


def apply_changes(
    notes: list[Note],
    predicate: FilterPredicate,
    mutator: Callable[[Note], None],
) -> int:
    for note in select_notes(notes, predicate):
        mutator(note)
    return len([note for note in notes if predicate(note)])
