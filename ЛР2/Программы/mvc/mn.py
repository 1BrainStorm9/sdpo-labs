"""Entry point: prints to the console, then repeats the same run into output.txt."""

from __future__ import annotations

from pathlib import Path

from controller import Controller
from model import ProductModel
from view import ConsoleView


def run(view: ConsoleView) -> None:
    controller = Controller(ProductModel(), view)
    controller.show_items()
    controller.show_item_information("Молоко")
    controller.show_item_information("Кофе")
    controller.show_item_information("Шоколад")


if __name__ == "__main__":
    run(ConsoleView())
    out_path = Path(__file__).with_name("output.txt")
    with out_path.open("w", encoding="utf-8") as fh:
        run(ConsoleView(fh))
    print(f"\nТот же вывод записан в {out_path.name}")
