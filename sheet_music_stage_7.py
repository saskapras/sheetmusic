# === Stage 7: Связи между сущностями ===
# Project: SheetMusic
from typing import List, Dict, Optional, Any


class Execution:
    def __init__(self, note_id: str, performer: str, date: str):
        self.note_id = note_id
        self.performer = performer
        self.date = date

    def to_dict(self) -> Dict[str, Any]:
        return {"note_id": self.note_id, "performer": self.performer, "date": self.date}


class Note:
    def __init__(self, note_id: str, title: str, composer: str,
                 arrangement: str, key: str):
        self.note_id = note_id
        self.title = title
        self.composer = composer
        self.arrangement = arrangement
        self.key = key

    def to_dict(self) -> Dict[str, Any]:
        return {
            "note_id": self.note_id,
            "title": self.title,
            "composer": self.composer,
            "arrangement": self.arrangement,
            "key": self.key,
        }


class SheetMusicLibrary:
    def __init__(self):
        self._notes: Dict[str, Note] = {}
        self._executions: List[Execution] = []

    def add_note(self, note: Note) -> None:
        self._notes[note.note_id] = note

    def add_execution(self, execution: Execution) -> None:
        self._executions.append(execution)

    def get_all_executions_for_note(self, note_id: str) -> List[Execution]:
        return [ex.to_dict() for ex in self._executions if ex.note_id == note_id]

    def check_integrity(self) -> bool:
        for ex in self._executions:
            if ex.note_id not in self._notes:
                return False
        return True


if __name__ == "__main__":
    library = SheetMusicLibrary()

    library.add_note(Note("n1", "Clair de Lune", "Debussy", "Solo piano", "C major"))
    library.add_note(Note("n2", "Für Elise", "Beethoven", "Solo piano", "E minor"))

    library.add_execution(Execution("n1", "Rubinstein", "1900"))
    library.add_execution(Execution("n1", "Horowitz", "1920"))
    library.add_execution(Execution("n2", "Argerich", "1980"))

    print("Executions for n1:", library.get_all_executions_for_note("n1"))
    print("Integrity check:", library.check_integrity())
