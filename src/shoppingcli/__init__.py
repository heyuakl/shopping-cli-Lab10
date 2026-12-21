"""Пакет для обработки товаров и корзины."""

__version__ = "1.0.0"

from .factories import discount, filter, tax, create_pipeline
from .decorators import log_calls, count_calls, retry
from .analyzers import ShoppingCart
from .pipeline import CheckoutPipeline

__all__ = [
    "discount",
    "filter",
    "tax",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "retry",
    "ShoppingCart",
    "CheckoutPipeline",
    "__version__"
]

