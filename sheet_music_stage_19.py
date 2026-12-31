# === Stage 19: Статусы записей ===
# Project: SheetMusic
from enum import Enum, auto


class NoteStatus(Enum):
    DRAFT = auto()
    IN_REVIEW = auto()
    READY = auto()
    PUBLISHED = auto()
    ARCHIVED = auto()
    RETIRED = auto()


TRANSITIONS = {
    NoteStatus.DRAFT: {NoteStatus.IN_REVIEW},
    NoteStatus.IN_REVIEW: {NoteStatus.READY, NoteStatus.DRAFT},
    NoteStatus.READY: {NoteStatus.PUBLISHED, NoteStatus.IN_REVIEW},
    NoteStatus.PUBLISHED: {NoteStatus.ARCHIVED, NoteStatus.IN_REVIEW},
    NoteStatus.ARCHIVED: {NoteStatus.RETIRED},
    NoteStatus.RETIRED: set(),
}


def can_transition(status, target):
    return target in TRANSITIONS.get(status, set())


def transitions_from(status):
    return list(TRANSITIONS.get(status, set()))


def next_valid_status(status, current):
    if can_transition(status, current):
        return current
    return None


def archive_status(status):
    if status == NoteStatus.PUBLISHED:
        return NoteStatus.ARCHIVED
    return None


def is_terminal(status):
    return not TRANSITIONS.get(status, set())
