"""Класс для анализа корзины товаров."""


class ShoppingCart:
    """Корзина с историей применённых операций."""

    def __init__(self, items: list):
        self._items = items
        self._history = []

    def __call__(self, operation):
        """Применяет операцию к товарам."""

        self._items = operation(self._items)
        self._history.append(operation.__name__)

    def __len__(self):
        """Возвращает количество товаров."""
        
        return len(self._items)

    def __str__(self):
        """Возвращает первые три товара."""

        result = "Содержимое корзины:\n"
        for item in self._items[:3]:
            result += (
                f"Товар: {item['name']}, "
                f"Цена: {item['price']} руб.\n"
            )
        if len(self._items) > 3:
            result += "..."
        return result

    def history(self):
        """Возвращает историю операций."""
        return self._history.copy()
