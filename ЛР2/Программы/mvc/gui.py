"""Tkinter view for the same model and controller: only the View is replaced."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from controller import Controller
from model import ProductModel


class TkView:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("Продукты — MVC")
        self.listbox = tk.Listbox(root, height=8, width=28, exportselection=False)
        self.listbox.grid(row=0, column=0, rowspan=3, padx=8, pady=8)
        self.entry = ttk.Entry(root, width=24)
        self.entry.grid(row=0, column=1, padx=8, pady=(8, 2), sticky="w")
        self.button = ttk.Button(root, text="Показать информацию")
        self.button.grid(row=1, column=1, padx=8, sticky="w")
        self.status = ttk.Label(root, text="", wraplength=320, justify="left")
        self.status.grid(row=2, column=1, padx=8, pady=8, sticky="nw")

    def show_item_list(self, item_type: str, items) -> None:
        self.root.title(f"{item_type} — MVC")
        self.listbox.delete(0, tk.END)
        for item in items:
            self.listbox.insert(tk.END, item)

    def show_item_information(self, item_type: str, item_name: str, item_info: dict) -> None:
        self.status.config(
            text=f"{item_name}: цена {item_info['price']} руб., "
            f"на складе {item_info['quantity']} шт."
        )

    def item_not_found(self, item_type: str, item_name: str) -> None:
        self.status.config(text=f'Ошибка: товара "{item_name}" нет в категории "{item_type}"')


def main() -> None:
    root = tk.Tk()
    view = TkView(root)
    controller = Controller(ProductModel(), view)
    controller.show_items()
    view.button.config(command=lambda: controller.show_item_information(view.entry.get().strip()))
    view.listbox.bind(
        "<<ListboxSelect>>",
        lambda _e: (
            view.entry.delete(0, tk.END),
            view.entry.insert(0, view.listbox.get(view.listbox.curselection())),
        ),
    )
    root.mainloop()


if __name__ == "__main__":
    main()
