# === Stage 13: Группировка ===
# Project: SheetMusic
from collections import Counter


def group_by_composer(notes):
    composers = Counter()
    for note in notes:
        composer = note.get("comp") or note.get("composer")
        if composer:
            composers[composer] += 1
    return dict(composers)


def group_by_composer_sorted(notes):
    composers = Counter()
    for note in notes:
        composer = note.get("comp") or note.get("composer")
        if composer:
            composers[composer] += 1
    return dict(sorted(composers.items(), key=lambda item: (-item[1], item[0])))
