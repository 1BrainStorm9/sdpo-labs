"""Abstract Factory: every plant produces a consistent family (sedan + SUV) of its own brand."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Car:
    brand: str
    body: str
    engine_l: float
    doors: int
    country: str

    def describe(self) -> str:
        return (
            f"{self.brand} ({self.body}): двигатель {self.engine_l} л, "
            f"дверей {self.doors}, сборка — {self.country}"
        )


class Sedan(Car):
    pass


class Suv(Car):
    pass


class CarFactory(ABC):
    @abstractmethod
    def create_sedan(self) -> Sedan: ...

    @abstractmethod
    def create_suv(self) -> Suv: ...


class ToyotaFactory(CarFactory):
    def create_sedan(self) -> Sedan:
        return Sedan("Toyota Camry", "седан", 2.5, 4, "Япония")

    def create_suv(self) -> Suv:
        return Suv("Toyota RAV4", "внедорожник", 2.0, 5, "Япония")


class BmwFactory(CarFactory):
    def create_sedan(self) -> Sedan:
        return Sedan("BMW 3 Series", "седан", 2.0, 4, "Германия")

    def create_suv(self) -> Suv:
        return Suv("BMW X5", "внедорожник", 3.0, 5, "Германия")


class LadaFactory(CarFactory):
    def create_sedan(self) -> Sedan:
        return Sedan("Lada Vesta", "седан", 1.6, 4, "Россия")

    def create_suv(self) -> Suv:
        return Suv("Lada Niva Travel", "внедорожник", 1.7, 5, "Россия")


FACTORIES: dict[str, type[CarFactory]] = {
    "Toyota": ToyotaFactory,
    "BMW": BmwFactory,
    "Lada": LadaFactory,
}


def order_cars(factory: CarFactory) -> list[Car]:
    """Client code works with the abstract factory only and never names a concrete brand."""
    return [factory.create_sedan(), factory.create_suv()]
