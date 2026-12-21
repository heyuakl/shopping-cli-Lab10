#!/bin/bash

# Обработка товаров со скидкой 10%
python main.py --input data/input.json --mode process --discount 10

# Фильтрация товаров по категории
python main.py --input data/input.json --category "Одежда"

# Добавление налога 20%
python main.py --input data/input.json --tax 0.2

# Просмотр статистики
python main.py --input data/input.json --mode stats

# Анализ корзины со скидкой
python main.py --input data/input.json --mode analyze --discount 15

# Подробный режим работы
python main.py --input data/input.json --verbose
