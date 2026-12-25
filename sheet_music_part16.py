# === Stage 16: Слияние записей ===
# Project: SheetMusic
from __future__ import annotations


def _normalize(value, missing=""):
    if value is None:
        return missing
    text = str(value).strip()
    return text or missing


def merge_notes(
    record_a,
    record_b,
    field,
    tie_breaker,
    prefer_first=None,
    prefer_first_values=None,
    prefer_second_values=None,
    prefer_empty=False,
    prefer_filled=True,
):
    value_a = _normalize(getattr(record_a, field, None))
    value_b = _normalize(getattr(record_b, field, None))

    if value_a == value_b:
        return value_a

    if prefer_first is not None and prefer_first_values is not None:
        if value_a in prefer_first_values:
            return value_a
        if value_b in prefer_first_values:
            return value_b

    if prefer_empty and value_a == "":
        return ""
    if prefer_empty and value_b == "":
        return ""

    if prefer_filled and value_b != "":
        return value_b
    if prefer_filled and value_a != "":
        return value_a

    if prefer_first is not None:
        return value_a if prefer_first else value_b

    if value_a != "":
        return value_a
    if value_b != "":
        return value_b

    return tie_breaker
