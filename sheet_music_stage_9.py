# === Stage 9: Сортировка записей ===
# Project: SheetMusic
sort_notes.py

from datetime import datetime

NOTES_FILE = "notes.json"


def load_notes(path=NOTES_FILE):
    with open(path, encoding="utf-8") as handle:
        return [dict(item) for item in json.load(handle)]


def sort_notes_by_title(notes, reverse=False):
    return sorted(notes, key=lambda note: note.get("title", "").lower(), reverse=reverse)


def sort_notes_by_created(notes, reverse=False):
    def sort_key(note):
        created = note.get("created")
        if isinstance(created, str):
            try:
                created = datetime.fromisoformat(created)
            except ValueError:
                created = datetime.min
        return (created, note.get("title", ""))

    return sorted(notes, key=sort_key, reverse=reverse)


def sort_notes(notes, by="title", reverse=False):
    if by == "created":
        return sort_notes_by_created(notes, reverse=reverse)
    return sort_notes_by_title(notes, reverse=reverse)


def save_notes(path, notes):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(notes, handle, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    notes = load_notes()
    sorted_notes = sort_notes(notes, by="title", reverse=False)
    save_notes(NOTES_FILE, sorted_notes)
    for note in sorted_notes:
        print(note["title"])
