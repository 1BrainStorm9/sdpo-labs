"""Консольное представление выводит список товаров и сообщения о поиске."""

from __future__ import annotations

import sys
from typing import TextIO


class ConsoleView:
    """Вывожу текст в переданный поток. Так один и тот же вывод можно отправить в консоль или в файл."""

    def __init__(self, out: TextIO | None = None) -> None:
        self.out = out or sys.stdout

    def show_item_list(self, item_type: str, items) -> None:
        print(f"Список: {item_type}", file=self.out)
        for item in items:
            print(f"  * {item}", file=self.out)

    def show_item_information(self, item_type: str, item_name: str, item_info: dict) -> None:
        print(
            f"{item_type}: {item_name} — цена {item_info['price']} руб., "
            f"на складе {item_info['quantity']} шт.",
            file=self.out,
        )

    def item_not_found(self, item_type: str, item_name: str) -> None:
        print(f'Ошибка: в категории "{item_type}" нет товара "{item_name}"', file=self.out)
