"""
Menu principal: um botão para cada categoria de aplicativos.
"""
import tkinter as tk

from services.catalog_loader import CATEGORIES
from ui.category_view import create_category_view


def create_menu(root):
    """
    Coloca na janela principal (root) um botão para cada categoria.
    """
    root.title("TuxBuilder")
    root.geometry(f"400x{len(CATEGORIES) * 75}")
    root.columnconfigure(0, weight=1)  # os botões ocupam toda a largura

    for row, (label, catalog_path) in enumerate(CATEGORIES.items()):
        # O "path=catalog_path" guarda o valor atual do loop dentro do lambda.
        # Sem isso, todos os botões abririam o último catálogo da lista.
        button = tk.Button(
            root,
            text=label,
            command=lambda path=catalog_path: create_category_view(root, path),
        )
        button.grid(row=row, column=0, sticky="nsew", padx=20, pady=15)
        root.rowconfigure(row, weight=1)  # os botões dividem a altura igualmente
