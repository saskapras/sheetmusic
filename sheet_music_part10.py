# === Stage 10: Текстовый поиск ===
# Project: SheetMusic
import re
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Note:
    title: str
    composer: str
    ensemble: str
    key: str


class SheetMusicLibrary:
    def __init__(self, notes: Optional[List[Note]] = None):
        self.notes = notes if notes is not None else []

    def search(self, query: str) -> List[Note]:
        query = query.strip().lower()
        return [
            note for note in self.notes
            if any(query in str(field).lower() for field in note.__dict__.values())
        ]


def highlight_matches(text: str, matches: List[str]) -> str:
    if not matches:
        return text
    match_regex = re.compile(
        "|".join(re.escape(match) for match in matches),
        re.IGNORECASE,
    )
    return match_regex.sub(lambda m: f"\u001b[1m{m.group(0)}\u001b[0m", text)


if __name__ == "__main__":
    library = SheetMusicLibrary([
        Note("Symphony No. 5", "Beethoven", "Orchestra", "C minor"),
        Note("Moonlight Sonata", "Beethoven", "Solo Piano", "C# minor"),
        Note("Für Elise", "Beethoven", "Solo Piano", "A minor"),
    ])
    for note in library.search("beethoven"):
        print(highlight_matches(note.title, ["beethoven"]))
