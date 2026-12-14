"""Запускаю пример и вывожу, какие машины выпускает каждый завод."""

from __future__ import annotations

from factory import FACTORIES, order_cars


def main() -> None:
    for plant, factory_cls in FACTORIES.items():
        print(f"Завод {plant}:")
        for car in order_cars(factory_cls()):
            print("  ", car.describe())


if __name__ == "__main__":
    main()
