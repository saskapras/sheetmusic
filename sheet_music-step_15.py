# === Stage 15: Поиск дубликатов ===
# Project: SheetMusic
def normalize_title(title):
    if not title:
        return ""
    return " ".join(title.strip().lower().split())


def normalize_composer(composer):
    if not composer:
        return ""
    return " ".join(composer.strip().lower().split())


def normalize_arrangement(arrangement):
    if not arrangement:
        return ""
    return " ".join(arrangement.strip().lower().split())


def normalize_key(key):
    if not key:
        return ""
    return " ".join(key.strip().lower().split())


def normalize_fields(note):
    return (
        normalize_title(note.get("title")),
        normalize_composer(note.get("composer")),
        normalize_arrangement(note.get("arrangement")),
        normalize_key(note.get("key")),
    )


def normalize_signature(note):
    return tuple(normalize_fields(note))


def find_duplicates(notes):
    signatures = [normalize_signature(note) for note in notes]
    seen = {}
    duplicates = []
    for index, signature in enumerate(signatures):
        if signature in seen:
            duplicates.append((seen[signature], index))
        else:
            seen[signature] = index
    return duplicates


def remove_duplicates(notes):
    seen = set()
    result = []
    for note in notes:
        key = normalize_signature(note)
        if key not in seen:
            seen.add(key)
            result.append(note)
    return result
