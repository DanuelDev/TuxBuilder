"""
Ponto de entrada do TuxBuilder. Execute com: python3 main.py
"""
import sys
import tkinter as tk
from tkinter import messagebox

from system.dependencies import check_system
from ui.menu import ICON_PATH, create_menu


def main():
    # Cria a janela principal, mas a deixa escondida enquanto mostramos os avisos
    root = tk.Tk()
    root.withdraw()

    # Faz as outras janelas (categorias e avisos) usarem o mesmo ícone
    root.iconphoto(True, tk.PhotoImage(file=ICON_PATH))

    # 1. Verifica se o sistema é compatível
    error = check_system()
    if error:
        messagebox.showerror("ERRO FATAL!", error, parent=root)
        sys.exit(1)

    # 2. Lembra o usuário de atualizar o sistema antes
    messagebox.showwarning(
        "ATENÇÃO!",
        "Antes de prosseguir, certifique-se de rodar o seguinte comando no terminal:\n\n"
        "sudo apt update && sudo apt upgrade",
        parent=root,
    )

    # 3. Monta o menu, mostra a janela e espera o usuário interagir
    create_menu(root)
    root.deiconify()
    root.mainloop()


if __name__ == "__main__":
    main()
