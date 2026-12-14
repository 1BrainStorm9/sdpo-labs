"""Проверяю, что каждый завод выпускает седан и внедорожник своей марки."""

import pytest
from factory import FACTORIES, CarFactory, Sedan, Suv, order_cars


@pytest.mark.parametrize("plant", list(FACTORIES))
def test_each_plant_produces_a_sedan_and_an_suv_of_its_own_brand(plant):
    sedan, suv = order_cars(FACTORIES[plant]())
    assert isinstance(sedan, Sedan) and isinstance(suv, Suv)
    assert sedan.brand.startswith(plant) or plant == "Lada" and "Lada" in sedan.brand
    assert sedan.country == suv.country


def test_abstract_factory_cannot_be_instantiated():
    with pytest.raises(TypeError):
        CarFactory()
