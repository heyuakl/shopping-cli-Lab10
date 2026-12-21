import argparse
import json
import logging
import sys
from pathlib import Path

from shoppingcli import (
    discount,
    filter,
    tax,
    ShoppingCart,
    CheckoutPipeline
)


# Создание аргументов командной строки
def create_parser():
    parser = argparse.ArgumentParser(
        description="Программа для обработки товаров интернет-магазина"
    )

    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Путь к входному JSON-файлу"
    )

    parser.add_argument(
        "--output", "-o",
        default="data/output.json",
        help="Путь для сохранения результата"
    )

    parser.add_argument(
        "--mode", "-m",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы"
    )

    parser.add_argument(
        "--discount",
        type=float,
        help="Размер скидки в процентах"
    )

    parser.add_argument(
        "--category",
        help="Категория товаров для фильтрации"
    )

    parser.add_argument(
        "--tax",
        type=float,
        help="Ставка налога (например: 0.2 для 20 процентов)"
    )

    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Подробный вывод работы программы"
    )

    return parser


# Загрузка данных из JSON-файла
def load_data(input_path):
    path = Path(input_path)

    if not path.exists():
        print(f"Ошибка: файл {path} не найден")
        return None, 1

    if path.is_dir():
        print(f"Ошибка: {path} является папкой, а не файлом")
        return None, 1

    try:
        with path.open("r", encoding="utf-8") as file:
            content = file.read()

        # Проверяем, пустой ли файл
        if not content.strip():
            print("Предупреждение: файл пустой, список товаров пуст")
            logging.warning(f"Пустой файл: {path}")
            return [], 0

        # Преобразуем JSON в Python-объект
        try:
            data = json.loads(content)

        except json.JSONDecodeError:
            logging.error(f"Некорректный JSON в файле: {path}")
            print("Ошибка: файл содержит некорректный JSON")
            return None, 3

        # Проверяем структуру данных
        if not isinstance(data, list):
            print("Ошибка: JSON должен содержать список товаров")
            return None, 3

        if data == []:
            print("Предупреждение: список товаров пуст")

        for item in data:
            if not isinstance(item, dict):
                print("Ошибка: каждый товар должен быть объектом")
                return None, 3

            if not all(key in item for key in ("name", "category", "price")):
                print("Ошибка: у товара отсутствуют обязательные поля")
                return None, 3

            if not isinstance(item["price"], (int, float)) or isinstance(item["price"], bool):
                print("Ошибка: цена должна быть числом")
                return None, 3

            if not isinstance(item["name"], str) or not isinstance(item["category"], str):
                print("Ошибка: название и категория должны быть строками")
                return None, 3

        logging.info(f"Загружен файл: {path} ({len(content)} символов)")
        return data, 0

    except PermissionError:
        logging.error(f"Нет разрешения на чтение файла: {path}")
        print("Ошибка: нет разрешения на чтение файла")
        return None, 1

    except OSError as error:
        logging.error(f"Ошибка чтения файла: {error}")
        print(f"Ошибка чтения файла: {error}")
        return None, 1


# Сохранение данных в JSON-файл
def save_data(output_path, data):
    path = Path(output_path)

    try:
        # Создаём папку, если её ещё нет
        path.parent.mkdir(parents=True, exist_ok=True)

        # Открываем файл для записи
        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        logging.info(f"Сохранён файл: {path}")
        print(f"Данные сохранены в файл: {path}")
        return True

    except PermissionError:
        logging.error(f"Нет разрешения на запись: {path}")
        print(f"Ошибка: нет разрешения на запись в {path}")
        return False

    except OSError as error:
        logging.error(f"Ошибка записи файла: {error}")
        print(f"Ошибка записи файла: {error}")
        return False


# Создание списка операций
def build_operations(args):
    operations = []

    if args.discount is not None:
        if args.discount < 0 or args.discount > 100:
            print("Ошибка: скидка должна быть от 0 до 100")
            return None

        operations.append(discount(args.discount))

    if args.category is not None:
        operations.append(filter(args.category))

    if args.tax is not None:
        if args.tax < 0:
            print("Ошибка: налог не может быть отрицательным")
            return None

        operations.append(tax(args.tax))

    return operations


# Режим обработки товаров
def process_products(products, args):
    operations = build_operations(args)

    if operations is None:
        return None

    if len(operations) == 0:
        print("Предупреждение: операции не выбраны. Данные не изменены.")

    pipeline = CheckoutPipeline(operations)

    if args.verbose:
        print("Запуск обработки товаров...")
        logging.debug("Запущен подробный режим обработки")

    result = pipeline.process(products, verbose=args.verbose)

    if args.verbose:
        print("Обработка завершена.")

    return result


# Режим анализа корзины
def analyze_products(products, args):
    operations = build_operations(args)

    if operations is None:
        return None

    if len(operations) == 0:
        print("Предупреждение: операции не выбраны. Данные не изменены.")

    cart = ShoppingCart(products)

    # Последовательно выполняем операции
    for operation in operations:
        cart(operation)

    print(cart)
    print("Количество товаров:", len(cart))
    print("История операций:", cart.history())

    return cart._items


# Вывод статистики
def show_stats(products):
    if len(products) == 0:
        print("Список товаров пуст")
        return

    prices = []
    categories = []

    for item in products:
        prices.append(item["price"])

        if item["category"] not in categories:
            categories.append(item["category"])

    average = sum(prices) / len(prices)

    print("Статистика товаров:")
    print("Количество товаров:", len(products))
    print("Средняя цена:", average)
    print("Минимальная цена:", min(prices))
    print("Максимальная цена:", max(prices))
    print("Категории:", categories)


# Настройка логирования
def setup_logging(verbose=False):
    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=log_path,
        level=logging.DEBUG if verbose else logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8"
    )


# Главная часть программы
if __name__ == "__main__":
    parser = create_parser()
    args = parser.parse_args()

    # Настраиваем логирование
    setup_logging(args.verbose)

    if args.verbose:
        logging.debug("Включён подробный режим")

    # Загружаем данные
    products, exit_code = load_data(args.input)

    if exit_code != 0:
        sys.exit(exit_code)
    result = None
    # Выбираем режим работы
    if args.mode == "process":
        result = process_products(products, args)

    elif args.mode == "analyze":
        result = analyze_products(products, args)

    elif args.mode == "stats":
        show_stats(products)
        result = products

    # Проверяем результат выполнения
    if result is None:
        sys.exit(1)

    # Сохраняем результат
    if not save_data(args.output, result):
        sys.exit(2)

    sys.exit(0)
