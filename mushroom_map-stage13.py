# === Stage 13: Постраничный вывод ===
# Project: MushroomMap
page = 1
page_size = 20
total = 0


def set_page(page, size):
    global page, page_size
    page = max(1, page)
    page_size = max(1, size)


def total_pages(total):
    return max(1, -(-total // page_size))


def load_records(page, page_size, read):
    start = (page - 1) * page_size
    return [read(i) for i in range(start, start + page_size)]


def page_info(page, total, page_size):
    total_pages_count = total_pages(total)
    return {
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages_count,
        "has_next": page < total_pages_count,
        "has_prev": page > 1,
        "first": 1,
        "last": total_pages_count,
    }


def render(page, total, page_size):
    info = page_info(page, total, page_size)
    return f"Страница {info['page']}/{info['total_pages']}, {total} записей, " \
           f"по {info['page_size']} на странице"
