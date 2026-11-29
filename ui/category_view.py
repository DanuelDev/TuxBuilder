"""
Janela de uma categoria: lista os aplicativos com caixas de seleção
e um botão para instalar os que foram marcados.
"""
import math
import tkinter as tk
from tkinter import messagebox

from services.catalog_loader import load_catalog
from services.installer import install_apps
from services.logger import open_log

# Quantidade de aplicativos por coluna
APPS_PER_COLUMN = 10


def create_category_view(parent, catalog_path):
    """
    Abre a janela com os aplicativos do catálogo informado.
    """
    apps = load_catalog(catalog_path)
    columns = math.ceil(len(apps) / APPS_PER_COLUMN)

    # Toplevel cria uma janela extra, que pertence à janela do menu (parent)
    window = tk.Toplevel(parent)
    window.title("TuxBuilder")

    title = tk.Label(window, text="Selecione os aplicativos:", font=("Arial", 11, "bold"))
    title.grid(row=0, column=0, columnspan=columns, pady=10)

    # Guarda, para cada app, se a caixa dele está marcada: {"VLC": BooleanVar}
    checkboxes = {}

    for index, name in enumerate(apps):
        # Preenche de cima para baixo: 10 apps na coluna 0, os próximos 10 na coluna 1...
        row = index % APPS_PER_COLUMN + 1  # +1 porque a linha 0 é o título
        column = index // APPS_PER_COLUMN

        checked = tk.BooleanVar(master=window)
        checkbox = tk.Checkbutton(window, text=name, variable=checked)
        checkbox.grid(row=row, column=column, sticky="w", padx=20)

        checkboxes[name] = checked

    install_button = tk.Button(
        window,
        text="Instalar",
        bg="#4CAF50",
        fg="white",
        width=15,
        command=lambda: on_install_click(window, apps, checkboxes),
    )
    install_button.grid(row=APPS_PER_COLUMN + 1, column=0, columnspan=columns, pady=30)


def on_install_click(window, apps, checkboxes):
    """
    Chamada quando o botão "Instalar" é clicado.
    """
    # Pega só os apps cuja caixa está marcada
    selected_apps = {}
    for name, checked in checkboxes.items():
        if checked.get():
            selected_apps[name] = apps[name]

    if not selected_apps:
        messagebox.showwarning("Aviso", "Nenhum aplicativo selecionado.", parent=window)
        return

    errors = install_apps(selected_apps)

    # Mostra o resultado e pergunta se o usuário quer ver o log (Sim/Não)
    if errors:
        wants_log = messagebox.askyesno(
            "Erro",
            "Falha na instalação:\n\n" + "\n".join(errors) + "\n\nDeseja abrir o log para ver os detalhes?",
            icon="error",
            parent=window,
        )
    else:
        wants_log = messagebox.askyesno(
            "Sucesso",
            "Aplicativos instalados com sucesso!\n"
            "Reinicie o sistema se necessário.\n\n"
            "Deseja abrir o log da instalação?",
            icon="info",
            parent=window,
        )

    if wants_log:
        open_log()
