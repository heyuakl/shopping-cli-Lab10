"""Класс конвейера обработки товаров."""

class CheckoutPipeline:
    """Последовательно применяет операции к товарам."""
    def __init__(self, operations):
        self._operations = list(operations)

    def process(self, items, verbose=False):
        current = items.copy()

        for operation in self._operations:

            if verbose:
                print(f"\nОперация: {operation.__name__}")

            current = operation(current)

            if verbose:
                print("Результат:")

                for item in current:
                    print(
                        f"Товар: {item['name']}, "
                        f"Цена: {item['price']} руб."
                    )

        return current

    def __len__(self):
        """Возвращает количество операций."""
        return len(self._operations)

    def __iter__(self):
        """Возвращает итератор операций."""
        return iter(self._operations)

