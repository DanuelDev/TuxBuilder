"""
Verifica se o sistema tem tudo que o TuxBuilder precisa para funcionar.
"""
import os

from services.catalog_loader import CATEGORIES


def check_system():
    """
    Devolve uma mensagem de erro explicando o que está faltando,
    ou None se estiver tudo certo.
    """
    if not os.path.exists("/etc/debian_version"):
        return ("Este programa é destinado a sistemas baseados em Debian/Ubuntu.\n"
                "Por favor, verifique seu sistema operacional e tente novamente.")

    if not os.path.exists("/usr/bin/pkexec"):
        return ("O 'pkexec' não foi encontrado no sistema.\n"
                "Instale-o com o seguinte comando no terminal:\n"
                "sudo apt install -y policykit-1")

    if not os.path.exists("/usr/bin/curl"):
        return ("O 'curl' não foi encontrado no sistema.\n"
                "Instale-o com o seguinte comando no terminal:\n"
                "sudo apt install -y curl")

    missing = []
    for catalog_path in CATEGORIES.values():
        if not os.path.exists(catalog_path):
            missing.append(os.path.basename(catalog_path))

    if missing:
        return ("Os seguintes catálogos não foram encontrados na pasta 'data':\n"
                + ", ".join(missing))

    return None
