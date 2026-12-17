# === Stage 14: Постраничный вывод ===
# Project: SheetMusic
page = 1
per_page = 20


def parse_args(argv):
    if not argv:
        return page, per_page
    values = []
    for arg in argv:
        if arg.startswith("--page="):
            values.append(("page", arg.split("=", 1)[1]))
        elif arg.startswith("--per-page="):
            values.append(("per_page", arg.split("=", 1)[1]))
        else:
            continue
    return values


def clamp(value, low, high):
    return max(low, min(high, value))


def get_page(argv):
    page, per_page = parse_args(argv)
    page = clamp(int(page[1]), 1, 10 ** 9)
    per_page = clamp(int(per_page[1]), 1, 10 ** 9)
    return page, per_page


def get_offset(page, per_page):
    return (page - 1) * per_page


def get_total_pages(total, per_page):
    if total <= 0:
        return 0
    return (total + per_page - 1) // per_page


def get_page_range(page, per_page, total):
    offset = get_offset(page, per_page)
    end = min(offset + per_page, total)
    return offset, end


def get_page_title(page, total, per_page):
    total_pages = get_total_pages(total, per_page)
    return f"Страница {page} из {total_pages} ({total} нот)"
