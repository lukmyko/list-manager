def add_item(items: list[int], value: int) -> list[int]:
    """Додає елемент до списку та повертає новий список."""
    return [*items, value]


def filter_above(items: list[int], threshold: int) -> list[int]:
    """Повертає елементи, більші за задане порогове значення."""
    return [x for x in items if x > threshold]


def summarize(items: list[int]) -> dict[str, float | int | None]:
    """Повертає базову статистику по списку чисел."""
    if not items:
        return {"count": 0, "min": None, "max": None, "avg": None}
    return {
        "count": len(items),
        "min": min(items),
        "max": max(items),
        "avg": sum(items) / len(items),
    }


sample = add_item([10, 25, 5, 40, 15], 30)
print("Список:", sample)
print("Більші за 15:", filter_above(sample, 15))
print("Статистика:", summarize(sample))