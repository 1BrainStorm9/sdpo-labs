"""В модели хранится список товаров и выполняется поиск по названию."""

from __future__ import annotations


class Model:
    """Задаёт методы для списка элементов, поиска и получения названия категории."""

    def __iter__(self):
        raise NotImplementedError

    def get(self, item: str):
        raise NotImplementedError

    @property
    def item_type(self) -> str:
        raise NotImplementedError


class ItemNotFound(Exception):
    pass


class ProductModel(Model):
    products = {
        "Молоко": {"price": 89.9, "quantity": 20},
        "Хлеб": {"price": 45.0, "quantity": 35},
        "Сыр": {"price": 520.0, "quantity": 8},
        "Яблоки": {"price": 130.5, "quantity": 50},
        "Кофе": {"price": 780.0, "quantity": 12},
    }
    _item_type = "Продукты"

    def __iter__(self):
        yield from self.products

    @property
    def item_type(self) -> str:
        return self._item_type

    def get(self, product: str) -> dict:
        try:
            return self.products[product]
        except KeyError:
            raise ItemNotFound(f'Товара "{product}" нет в списке') from None
