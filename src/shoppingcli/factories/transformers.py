"""Фабрики операций для обработки товаров."""


def discount(percent: float):
    """Создаёт функцию применения скидки."""
    def apply_disc(items):
        res = []
        for item in items:
            new = item.copy()
            new["price"] = new["price"] * (1 - percent / 100)
            res.append(new)
        return res
    return apply_disc

def filter(category: str):
    """Создаёт функцию фильтрации по категории."""
    def apply_filter(items):
        res = []

        for item in items:
            if item["category"] == category:
                res.append(item.copy())
        return res
    return apply_filter


def tax(rate: float):
    """Создаёт функцию добавления налога."""
    def apply_tax(items):
        res = []

        for item in items:
            new = item.copy()
            new["price"] = new["price"] + new["price"] * rate
            res.append(new)
        return res
    return apply_tax


def create_pipeline(oper):
    """Создаёт последовательность операций."""
    def pipeline(data):
        res = data
        for operations in oper:
            res = operations(res)
        return res
    return pipeline