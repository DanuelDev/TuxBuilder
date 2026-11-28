"""
Menu principal: o ícone do TuxBuilder e um botão para cada categoria de aplicativos.
"""
import os
import tkinter as tk

from services.catalog_loader import CATEGORIES, PROJECT_DIR
from ui.category_view import create_category_view

# Ícone do TuxBuilder (256x256).
ICON_PATH = os.path.join(PROJECT_DIR, "assets", "icon.png")


def create_menu(root):
    """
    Coloca na janela principal (root) o ícone e um botão para cada categoria.
    """
    root.title("TuxBuilder")
    root.geometry(f"400x{len(CATEGORIES) * 75 + 160}")  # +160 para o ícone
    root.columnconfigure(0, weight=1)  # os botões ocupam toda a largura

    # Ícone no topo, reduzido pela metade (256 -> 128 pixels)
    icon = tk.PhotoImage(file=ICON_PATH).subsample(2)
    icon_label = tk.Label(root, image=icon)
    icon_label.image = icon  # guarda a imagem; sem isso o Python a apaga e o ícone some
    icon_label.grid(row=0, column=0, pady=(15, 0))

    for index, (label, catalog_path) in enumerate(CATEGORIES.items()):
        row = index + 1  # +1 porque a linha 0 é o ícone

        # O "path=catalog_path" guarda o valor atual do loop dentro do lambda.
        # Sem isso, todos os botões abririam o último catálogo da lista.
        button = tk.Button(
            root,
            text=label,
            command=lambda path=catalog_path: create_category_view(root, path),
        )
        button.grid(row=row, column=0, sticky="nsew", padx=20, pady=15)
        root.rowconfigure(row, weight=1)  # os botões dividem a altura igualmente
