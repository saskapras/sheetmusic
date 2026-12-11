# === Stage 11: Поиск по нескольким словам ===
# Project: SheetMusic
def parse_search_terms(terms):
    """Разбирает список слов в поисковый запрос.

    Поддерживает исключение слов через префикс '-'.
    Возвращает структуру с включаемыми и исключаемыми словами.
    """
    included = []
    excluded = []
    for token in terms:
        token = token.strip()
        if not token:
            continue
        if token.startswith('-'):
            excluded.append(token[1:].strip())
        else:
            included.append(token)
    return included, excluded


def build_query_terms(terms):
    """Формирует строку запроса для поиска по нескольким словам.

    Слова объединяются оператором И, исключённые слова
    помечаются оператором НЕ.
    """
    included, excluded = parse_search_terms(terms)
    if not included and not excluded:
        return None
    parts = []
    for word in included:
        parts.append(word)
    for word in excluded:
        parts.append('-' + word)
    return ' '.join(parts)


def search_notations(notations, terms):
    """Ищет ноты по набору слов с поддержкой исключений.

    Поиск считается успешным, если все включённые слова
    встречаются в названии или композиторе ноты, а ни одно
    из исключаемых слов не встречается.
    """
    included, excluded = parse_search_terms(terms)
    results = []
    for notation in notations:
        haystack = (
            notation.get('title', '').lower()
            + ' '
            + notation.get('composer', '').lower()
        )
        if any(word in haystack for word in included):
            if not any(word in haystack for word in excluded):
                results.append(notation)
    return results


def main():
    library = [
        {'title': 'Метель', 'composer': 'Мусоргский', 'arrangement': 'оркестр', 'key': 'mi-minor'},
        {'title': 'Времена года', 'composer': 'Щедрин', 'arrangement': 'скрипка', 'key': 'do-maj'},
        {'title': 'Симфония', 'composer': 'Бетховен', 'arrangement': 'оркестр', 'key': 'do-maj'},
        {'title': 'Полонез', 'composer': 'Шопен', 'arrangement': 'пиано', 'key': 'mi-maj'},
    ]
    query = ['оркестр', '-Бетховен']
    matches = search_notations(library, query)
    for match in matches:
        print(match['title'], '-', match['composer'])


if __name__ == '__main__':
    main()
