"""Проверяю список товаров, вывод цены и обработку поиска отсутствующего товара."""

import io

import pytest
from controller import Controller
from model import ItemNotFound, Model, ProductModel
from view import ConsoleView


def run(action):
    buf = io.StringIO()
    action(Controller(ProductModel(), ConsoleView(buf)))
    return buf.getvalue()


def test_item_list_contains_all_five_products():
    out = run(lambda c: c.show_items())
    assert all(name in out for name in ("Молоко", "Хлеб", "Сыр", "Яблоки", "Кофе"))


def test_known_product_prints_price_and_quantity():
    assert "цена 89.9" in run(lambda c: c.show_item_information("Молоко"))


def test_unknown_product_is_reported_instead_of_crashing():
    assert "нет товара" in run(lambda c: c.show_item_information("Шоколад"))


def test_model_raises_item_not_found_for_unknown_product():
    with pytest.raises(ItemNotFound):
        ProductModel().get("Шоколад")


def test_base_model_methods_are_abstract():
    with pytest.raises(NotImplementedError):
        Model().get("x")
