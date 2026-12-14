"""Контроллер берёт данные из модели и передаёт их представлению."""

from __future__ import annotations

from model import ItemNotFound


class Controller:
    def __init__(self, model, view) -> None:
        self.model, self.view = model, view

    def show_items(self) -> None:
        self.view.show_item_list(self.model.item_type, list(self.model))

    def show_item_information(self, item_name: str) -> None:
        try:
            item_info = self.model.get(item_name)
        except ItemNotFound:
            self.view.item_not_found(self.model.item_type, item_name)
        else:
            self.view.show_item_information(self.model.item_type, item_name, item_info)
